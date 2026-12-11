"""Sensor class: SpoolLocation."""

from __future__ import annotations

import logging
from typing import Any

from homeassistant.components.sensor import SensorEntity
from homeassistant.config_entries import ConfigEntry
from homeassistant.core import HomeAssistant, callback
from homeassistant.helpers.device_registry import DeviceInfo
from homeassistant.helpers.entity import generate_entity_id
from homeassistant.helpers.update_coordinator import CoordinatorEntity

from ..const import CONF_URL, DOMAIN

_LOGGER = logging.getLogger(__name__)

ICON = "mdi:printer-3d-nozzle"


class SpoolLocation(CoordinatorEntity[Any], SensorEntity):
    """Sensor for spool location - text sensor."""

    def __init__(
        self,
        hass: HomeAssistant,
        coordinator: Any,
        spool_data: dict[str, Any],
        config_entry: ConfigEntry,
    ) -> None:
        """Initialize the location sensor."""
        super().__init__(coordinator)

        self.config = hass.data[DOMAIN]
        self._spool = spool_data
        self.spool_id = spool_data["id"]
        self._entry = config_entry
        self._attr_available = True

        self.entity_id = generate_entity_id(
            "sensor.{}", f"spoolman_spool_{spool_data['id']}_location", hass=hass
        )
        self._attr_unique_id = (
            f"spoolman_{self._entry.entry_id}_spool_{spool_data['id']}_location"
        )
        self._attr_has_entity_name = True
        self._attr_translation_key = "location"
        self._attr_icon = "mdi:map-marker"

        # Set device info to match spool device
        self._attr_device_info = DeviceInfo(
            identifiers={
                (DOMAIN, self.config[CONF_URL], f"spool_{self._spool['id']}")  # type: ignore[arg-type]
            },
        )

    @callback
    def _handle_coordinator_update(self) -> None:
        """Handle updated data from the coordinator."""
        spool_data = next(
            (
                s
                for s in self.coordinator.data.get("spools", [])
                if s["id"] == self.spool_id
            ),
            None,
        )

        if spool_data is None:
            _LOGGER.warning(
                "SpoolManCoordinator: Spool with ID '%s' not found in coordinator data. Marking as unavailable.",
                self.spool_id,
            )
            self._attr_available = False
            self.async_write_ha_state()
            return

        self._attr_available = True
        self._spool = spool_data
        self.async_write_ha_state()

    @property  # type: ignore[misc]
    def state(self) -> str:
        """Return the location."""
        return str(self._spool.get("location", "Unknown"))

    async def async_update(self) -> None:
        """Fetch the latest data from the coordinator."""
        await self.coordinator.async_request_refresh()
