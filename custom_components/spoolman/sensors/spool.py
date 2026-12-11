"""Sensor class: Spool."""

from __future__ import annotations

import logging
from typing import Any

from homeassistant.components.sensor import SensorDeviceClass, SensorEntity
from homeassistant.components.sensor.const import SensorStateClass
from homeassistant.config_entries import ConfigEntry
from homeassistant.const import UnitOfMass
from homeassistant.core import HomeAssistant, callback
from homeassistant.helpers import device_registry as dr, entity_registry as er
from homeassistant.helpers.device_registry import DeviceInfo
from homeassistant.helpers.entity import generate_entity_id
from homeassistant.helpers.update_coordinator import CoordinatorEntity

from ..const import (
    CONF_CREATE_AREAS,
    CONF_URL,
    DOMAIN,
    EVENT_THRESHOLD_EXCEEDED,
    NOTIFICATION_THRESHOLDS,
    SPOOLMAN_INFO_PROPERTY,
)
from ..helpers.device_info import device_info_dict

_LOGGER = logging.getLogger(__name__)

ICON = "mdi:printer-3d-nozzle"


class Spool(CoordinatorEntity[Any], SensorEntity):
    """Representation of a Spoolman Sensor."""

    def __init__(
        self,
        hass: HomeAssistant,
        coordinator: Any,
        spool_data: dict[str, Any],
        idx: int,
        config_entry: ConfigEntry,
        image_url: str | None,
    ) -> None:
        """Spoolman home assistant spool sensor init."""
        super().__init__(coordinator)

        self.config = hass.data[DOMAIN]

        self._spool = spool_data
        self.spool_id = spool_data["id"]
        self.handled_threshold_events: list[str] = []
        self._filament = self._spool["filament"]
        self._attr_entity_picture = image_url
        self._attr_available = True
        self._entry = config_entry

        # Set entity properties first
        self.entity_id = generate_entity_id(
            "sensor.{}", f"spoolman_spool_{spool_data['id']}", hass=hass
        )
        self._attr_unique_id = (
            f"spoolman_{self._entry.entry_id}_spool_{spool_data['id']}"
        )
        # Main entity of the spool device: its name is the device name.
        self._attr_has_entity_name = True
        self._attr_name = None
        self._attr_device_class = SensorDeviceClass.WEIGHT
        self._attr_state_class = SensorStateClass.MEASUREMENT
        self._attr_native_unit_of_measurement = UnitOfMass.GRAMS
        self._attr_icon = ICON
        self.idx = idx  # Keep for backwards compatibility, but don't use for lookups

        # Now assign device info (requires entity_id to be set)
        self.assign_name_and_location()

    def assign_name_and_location(self) -> None:
        """Update sensor name and device (spool as device, location as via_device)."""

        vendor_name = self._filament.get("vendor", {}).get("name")

        if self._filament.get("name") is None or self._filament.get("material") is None:
            spool_name = f"Spoolman Spool {self._spool['id']}"
            _LOGGER.warning(
                "SpoolManCoordinator: Spool with ID '%s' has no 'name' or 'material' set in filament. Using default name.",
                self._spool["id"],
            )
        elif vendor_name is None:
            spool_name = f"{self._filament['name']} {self._filament.get('material')}"
            _LOGGER.warning(
                "SpoolManCoordinator: Spool with ID '%s' has no 'vendor' set in filament. Using default name.",
                self._spool["id"],
            )
        else:
            spool_name = f"{vendor_name} {self._filament['name']} {self._filament.get('material')}"
            _LOGGER.debug(
                "SpoolManCoordinator: Spool with ID '%s' has 'vendor' set in filament. Using vendor name.",
                self._spool["id"],
            )

        location_name = (
            self._spool.get("location", "Unknown")
            if self._spool["archived"] is False
            else "Archived"
        )

        # Create location hub device (via_device)
        spoolman_info = self.config[SPOOLMAN_INFO_PROPERTY]
        location_device_info = DeviceInfo(
            identifiers={
                (DOMAIN, self.config[CONF_URL], f"location_{location_name}")  # type: ignore[arg-type]
            },
            translation_key="location_hub",
            translation_placeholders={"location": location_name},
            manufacturer="https://github.com/Donkie/Spoolman",
            model="Spoolman Location Hub",
            configuration_url=self.config[CONF_URL],
            suggested_area=location_name
            if self.config.get(CONF_CREATE_AREAS, True)
            else None,
            sw_version=f"{spoolman_info.get('version', 'unknown')} ({spoolman_info.get('git_commit', 'unknown')})",
        )

        # Spool device; its link to the location hub is set via via_device_id
        # below (the DeviceInfo via_device tuple is deprecated, #887).
        spool_device_info = DeviceInfo(
            identifiers={
                (DOMAIN, self.config[CONF_URL], f"spool_{self._spool['id']}")  # type: ignore[arg-type]
            },
            name=spool_name,
            manufacturer=vendor_name if vendor_name else "Unknown",
            model=f"{self._filament.get('material', 'Unknown')} - {self._filament.get('name', 'Unknown')}",
            configuration_url=self.config[CONF_URL],
            sw_version=f"Spool ID: {self._spool['id']}",
        )

        # Ensure location hub device exists first
        if self.coordinator.config_entry is not None:
            device_registry = dr.async_get(self.coordinator.hass)

            # Create or get location hub
            location_device = device_registry.async_get_or_create(
                config_entry_id=self.coordinator.config_entry.entry_id,
                **device_info_dict(location_device_info),
            )

            # Create or get spool device
            spool_device = device_registry.async_get_or_create(
                config_entry_id=self.coordinator.config_entry.entry_id,
                **device_info_dict(spool_device_info),
            )
            # async_update_device works on all supported HA versions; the
            # via_device_id kwarg of async_get_or_create is newer.
            if spool_device.via_device_id != location_device.id:
                spool_device = (
                    device_registry.async_update_device(
                        spool_device.id, via_device_id=location_device.id
                    )
                    or spool_device
                )

            # Only update entity if it already exists, otherwise device_info will be used during entity creation
            entity_registry = er.async_get(self.coordinator.hass)
            existing_entity = entity_registry.async_get(self.entity_id)
            if existing_entity:
                self.registry_entry = entity_registry.async_update_entity(
                    self.entity_id, device_id=spool_device.id
                )

        self._attr_device_info = spool_device_info
        self._spool_name = spool_name  # used in log messages

    @callback
    def _handle_coordinator_update(self) -> None:
        """Handle updated data from the coordinator."""
        # Use ID-based lookup instead of index to prevent IndexError
        spool_data = next(
            (
                s
                for s in self.coordinator.data.get("spools", [])
                if s["id"] == self.spool_id
            ),
            None,
        )

        if spool_data is None:
            # Spool was deleted or filtered out (e.g., archived)
            _LOGGER.warning(
                "SpoolManCoordinator: Spool with ID '%s' not found in coordinator data. Marking as unavailable.",
                self.spool_id,
            )
            self._attr_available = False
            self.async_write_ha_state()
            return

        self._attr_available = True
        self._spool = spool_data
        self._filament = spool_data["filament"]

        _LOGGER.debug("SpoolManCoordinator: Spool %s", self._spool)
        _LOGGER.debug("SpoolManCoordinator: Filament %s", self._filament)

        self.assign_name_and_location()

        # Always publish the new state, even when usage can't be calculated
        # (#850: filaments without a weight never refreshed remaining weight).
        if self._filament.get("weight") is None:
            _LOGGER.debug(
                "SpoolManCoordinator: Spool with ID '%s' has no 'weight' set in filament. Can't calculate usage.",
                self._spool["id"],
            )
        elif self._spool.get("used_weight") is None:
            _LOGGER.debug(
                "SpoolManCoordinator: Spool with ID '%s' has no 'used_weight' set. Can't calculate usage.",
                self._spool["id"],
            )
        else:
            self._spool["used_percentage"] = (
                round(self._spool["used_weight"] / self._filament["weight"], 3) * 100
            )
            if self._spool["archived"] is False:
                self.check_for_threshold(self._spool, self._spool["used_percentage"])

        self.async_write_ha_state()

    @property
    def extra_state_attributes(self) -> dict[str, Any]:
        """Return all attributes for backward compatibility during migration.

        Users can migrate to dedicated sensors at their own pace.
        This maintains compatibility with existing automations and scripts.
        """
        return self.flatten_dict(self._spool)

    def check_for_threshold(
        self, spool: dict[str, Any], used_percentage: float
    ) -> None:
        """Check if the used percentage is above a threshold and fire an event if it is."""
        for key, _value in sorted(
            NOTIFICATION_THRESHOLDS.items(), key=lambda x: x[1], reverse=True
        ):
            threshold_name = key
            config_threshold = self.config[f"notification_threshold_{threshold_name}"]

            if threshold_name in self.handled_threshold_events:
                _LOGGER.debug(
                    "SpoolManCoordinator.check_for_threshold: '%s' already handled for spool '%s' in '%s' with '%s'",
                    threshold_name,
                    self._spool_name,
                    self._spool.get("location", "Unknown"),
                    used_percentage,
                )
                break

            if used_percentage >= config_threshold:
                _LOGGER.debug(
                    "SpoolManCoordinator.check_for_threshold: '%s' reached for spool '%s' in '%s' with '%s'",
                    threshold_name,
                    self._spool_name,
                    self._spool.get("location", "Unknown"),
                    used_percentage,
                )
                self.hass.bus.fire(
                    EVENT_THRESHOLD_EXCEEDED,
                    {
                        "entity_id": self.entity_id,
                        "spool": spool,
                        "threshold_name": threshold_name,
                        "threshold_value": config_threshold,
                        "used_percentage": used_percentage,
                    },
                )
                self.handled_threshold_events.append(threshold_name)
                break

    def flatten_dict(
        self, d: Any, parent_key: str = "", sep: str = "_"
    ) -> dict[str, Any]:
        """Flatten a nested dictionary into single-level keys."""
        flat_dict: dict[str, Any] = {}
        if isinstance(d, dict):
            for key, value in d.items():
                new_key = f"{parent_key}{sep}{key}" if parent_key else key
                if isinstance(value, dict):
                    flat_dict.update(self.flatten_dict(value, new_key, sep=sep))
                elif isinstance(value, str):
                    flat_dict[new_key] = value.strip()
                else:
                    flat_dict[new_key] = value
            return flat_dict
        return {}

    @property
    def native_value(self) -> float | int:
        """Return the remaining weight of the spool (g); HA converts units (#898)."""
        value = round(self._spool.get("remaining_weight") or 0, 3)
        return value if isinstance(value, int | float) else 0

    async def async_update(self) -> None:
        """Fetch the latest data from the coordinator."""
        await self.coordinator.async_request_refresh()
