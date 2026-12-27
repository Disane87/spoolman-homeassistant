"""Spoolman home assistant data coordinator."""

from __future__ import annotations

import asyncio
import logging
from dataclasses import dataclass
from datetime import UTC, datetime, timedelta
from typing import TYPE_CHECKING, Any, cast

from homeassistant.config_entries import ConfigEntry
from homeassistant.core import HomeAssistant
from homeassistant.helpers.aiohttp_client import async_get_clientsession
from homeassistant.helpers.update_coordinator import DataUpdateCoordinator, UpdateFailed

from .classes.klipper_api import KlipperAPI
from .classes.spoolman_api import SpoolmanAPI

from .const import (
    CONF_KLIPPER_POWER_ENTITY,
    CONF_SHOW_ARCHIVED,
    CONF_UPDATE_INTERVAL,
    CONF_URL,
    DOMAIN,
    KLIPPER_URL,
    SPOOLMAN_API_WRAPPER,
)

if TYPE_CHECKING:
    from .models import (
        CoordinatorData,
        ExtraFieldMetadata,
        FilamentData,
        SpoolData,
    )

_LOGGER = logging.getLogger(__name__)


@dataclass
class SpoolmanRuntimeData:
    """Typed container stored on ``ConfigEntry.runtime_data``.

    Replaces the legacy ``hass.data[DOMAIN]`` dict for new code paths
    (Platinum quality scale rule ``runtime-data``). Legacy sensor
    classes still read ``hass.data[DOMAIN]`` directly during the
    gradual migration; the controller in ``__init__.py`` keeps both
    in sync until the legacy classes are migrated separately.
    """

    coordinator: SpoolManCoordinator
    api: SpoolmanAPI
    url: str
    klipper_active_spool: int | None = None


SpoolmanConfigEntry = ConfigEntry[SpoolmanRuntimeData]


class SpoolManCoordinator(DataUpdateCoordinator["CoordinatorData"]):
    """Coordinator that polls the Spoolman API."""

    spoolman_api: SpoolmanAPI

    def __init__(self, hass: HomeAssistant, entry: ConfigEntry) -> None:
        """Initialize the coordinator."""
        _LOGGER.debug("SpoolManCoordinator.__init__")

        url = entry.data[CONF_URL]
        update_interval = entry.data[CONF_UPDATE_INTERVAL]

        super().__init__(
            hass,
            _LOGGER,
            name="Spoolman data",
            update_interval=timedelta(minutes=update_interval),
        )
        self.hass = hass
        self._klipper_ready = False
        self.config_entry = entry
        self.spoolman_api = SpoolmanAPI(url, session=async_get_clientsession(hass))

        hass.data[DOMAIN] = {
            **entry.data,
            SPOOLMAN_API_WRAPPER: self.spoolman_api,
            "coordinator": self,
            "klipper_active_spool": None,
        }

    def _can_poll_klipper(self, entity_id: str | None) -> bool:
        """Keep the last decision during outages, starting paused if configured."""
        if not entity_id:
            return True

        power = self.hass.states.get(entity_id)
        if power is not None and power.state in ("on", "off"):
            self._klipper_ready = (
                power.state == "on"
                and datetime.now(UTC) - power.last_changed >= timedelta(minutes=1)
            )
        return self._klipper_ready

    async def _async_update_data(self) -> CoordinatorData:
        """Fetch the latest spool / filament data from Spoolman."""
        _LOGGER.debug("SpoolManCoordinator._async_update_data")
        config = self.hass.data[DOMAIN]

        show_archived = config.get(CONF_SHOW_ARCHIVED, False)

        try:
            spools = await self.spoolman_api.get_spools(
                {"allow_archived": show_archived}
            )
            filaments = await self.spoolman_api.get_filaments({})
            try:
                spool_extra_fields = await self.spoolman_api.get_extra_fields("spool")
            except Exception as exception:
                # Older Spoolman versions or transient errors: degrade gracefully.
                _LOGGER.debug(
                    "Could not fetch spool extra-field metadata: %s", exception
                )
                spool_extra_fields = {}
            # Merge two location sources (issue #854):
            #   * /setting/locations — the full UI-managed Locations page,
            #     including empty locations not used by any spool.
            #   * /location — locations actually referenced by spools, which
            #     can include values absent from the settings list.
            # Either endpoint may be missing on older Spoolman versions, so
            # each is fetched independently and failures degrade gracefully.
            try:
                setting_locations = await self.spoolman_api.get_setting_locations()
            except Exception as exception:
                _LOGGER.debug("Could not fetch setting locations: %s", exception)
                setting_locations = None
            try:
                spool_locations = await self.spoolman_api.get_locations()
            except Exception as exception:
                # /location endpoint isn't on every Spoolman version; fall back
                # to deriving from spools at the consumer side.
                _LOGGER.debug("Could not fetch locations: %s", exception)
                spool_locations = None
            if setting_locations is None and spool_locations is None:
                locations = None
            else:
                merged: set[str] = set()
                merged.update(setting_locations or [])
                merged.update(spool_locations or [])
                locations = sorted(merged)
        except asyncio.CancelledError:  # pragma: no cover — shutdown path
            _LOGGER.debug("Data update was cancelled")
            raise
        except Exception as exception:
            raise UpdateFailed(
                f"Error fetching data from API: {exception}"
            ) from exception

        # Calculate total remaining weight for each filament from non-archived spools
        filament_remaining_weights = {}
        filament_spool_counts: dict[Any, int] = {}
        for spool in spools:
            if not spool.get("archived", False):  # Only count non-archived spools
                filament_id = spool.get("filament", {}).get("id")
                if filament_id is not None:
                    filament_spool_counts[filament_id] = (
                        filament_spool_counts.get(filament_id, 0) + 1
                    )
                remaining_weight = spool.get("remaining_weight", 0)
                if filament_id is not None and remaining_weight is not None:
                    if filament_id not in filament_remaining_weights:
                        filament_remaining_weights[filament_id] = 0
                    filament_remaining_weights[filament_id] += remaining_weight

        # Add total remaining weight and active spool count to each filament
        # (spool_count is used by the README filament card, #888).
        for filament in filaments:
            filament_id = filament.get("id")
            filament["total_remaining_weight"] = filament_remaining_weights.get(
                filament_id, 0
            )
            filament["spool_count"] = filament_spool_counts.get(filament_id, 0)

        # Ensure the attribute exists consistently for all spools.
        for spool in spools:
            spool["klipper_active_spool"] = False

        try:
            klipper_url = config.get(KLIPPER_URL, "")
            if klipper_url and self._can_poll_klipper(
                config.get(CONF_KLIPPER_POWER_ENTITY)
            ):
                klipper_active_spool: int | None = await KlipperAPI(
                    klipper_url, session=async_get_clientsession(self.hass)
                ).get_active_spool_id()
                if klipper_active_spool is not None:
                    for spool in spools:
                        spool["klipper_active_spool"] = (
                            spool["id"] == klipper_active_spool
                        )
        except Exception as exception:
            _LOGGER.error(f"Error processing Klipper API data: {exception}")

        # Fall back to deriving locations from spools when Spoolman doesn't
        # expose /location, so older servers keep working.
        if locations is None:
            locations = sorted(
                {spool["location"] for spool in spools if spool.get("location")}
            )

        # Cast at the API → typed boundary. Spoolman returns plain dicts;
        # the TypedDict shape is documented by ``models.py`` and used by
        # downstream consumers.
        return {
            "spools": cast("list[SpoolData]", spools),
            "filaments": cast("list[FilamentData]", filaments),
            "extra_fields": cast(
                "dict[str, dict[str, ExtraFieldMetadata]]",
                {"spool": spool_extra_fields},
            ),
            "locations": locations,
        }

    async def async_cleanup_extra_fields(self) -> None:
        """Cleanup orphaned extra field entities - can be called externally."""
        await self._async_cleanup_extra_fields_on_update()

    async def _async_cleanup_extra_fields_on_update(self) -> None:
        """Cleanup orphaned extra field entities after data update."""
        try:
            from homeassistant.helpers import entity_registry as er

            # Don't run cleanup if we don't have data yet
            if not self.data:
                _LOGGER.debug("Skipping extra field cleanup - no data available yet")
                return

            assert self.config_entry is not None  # set in __init__
            entity_reg = er.async_get(self.hass)
            entities = er.async_entries_for_config_entry(
                entity_reg, self.config_entry.entry_id
            )

            spools = self.data.get("spools", [])

            # Build a set of currently existing extra field unique_ids
            current_extra_field_unique_ids = set()
            for spool in spools:
                spool_id = spool.get("id")
                extra_data = spool.get("extra", {})
                for field_key in extra_data:
                    safe_field_key = (
                        field_key.lower().replace(" ", "_").replace("-", "_")
                    )
                    unique_id = f"spoolman_{self.config_entry.entry_id}_spool_{spool_id}_extra_{safe_field_key}"
                    current_extra_field_unique_ids.add(unique_id)

            removed_count = 0
            for entity in entities:
                # Check if this is an extra field entity (contains "_extra_" in unique_id)
                if entity.unique_id and "_extra_" in entity.unique_id:
                    # If it's not in the current set, it should be removed
                    if entity.unique_id not in current_extra_field_unique_ids:
                        _LOGGER.info(
                            f"Removing orphaned extra field entity during update: {entity.entity_id}"
                        )
                        entity_reg.async_remove(entity.entity_id)
                        removed_count += 1

            if removed_count > 0:
                _LOGGER.info(
                    f"Update cleanup: Removed {removed_count} orphaned extra field entity/entities"
                )
        except asyncio.CancelledError:  # pragma: no cover — shutdown race
            _LOGGER.debug("Extra field cleanup was cancelled")
        except Exception as e:  # pragma: no cover — defensive catch-all
            _LOGGER.error(f"Error during extra field cleanup: {e}", exc_info=True)
