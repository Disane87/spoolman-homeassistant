"""Spoolman home assistant integration."""

from __future__ import annotations

import logging
from pathlib import Path
from typing import Any

import homeassistant.helpers.config_validation as cv
from homeassistant.const import Platform
from homeassistant.core import Event, HomeAssistant, ServiceCall
from homeassistant.exceptions import HomeAssistantError
from homeassistant.helpers import device_registry as dr, entity_registry as er

from custom_components.spoolman.schema_helper import SchemaHelper

from .const import (
    CONF_URL,
    DOMAIN,
    LEGACY_IMAGE_PATH,
    SPOOLMAN_API_WRAPPER,
    SPOOLMAN_PATCH_SPOOL_SERVICENAME,
    SPOOLMAN_USE_SPOOL_FILAMENT_SERVICENAME,
)
from .coordinator import SpoolManCoordinator, SpoolmanConfigEntry, SpoolmanRuntimeData

_LOGGER = logging.getLogger(__name__)

PLATFORMS = [Platform.SENSOR, Platform.SELECT, Platform.BINARY_SENSOR]

# Integration can only be set up from config entries
CONFIG_SCHEMA = cv.config_entry_only_config_schema(DOMAIN)


async def async_setup_platform(
    hass: HomeAssistant,
    config: dict[str, Any],
    add_devices: Any,
    discovery_info: Any | None = None,
) -> None:
    """Set up Spoolman sensor."""
    _LOGGER.debug("__init__.async_setup_platform")


async def async_setup(hass: HomeAssistant, config: dict[str, Any]) -> bool:
    """Set up the Spoolman component."""
    _LOGGER.debug("__init__.async_setup")
    return True


async def async_setup_entry(hass: HomeAssistant, entry: SpoolmanConfigEntry) -> bool:
    """Set up the Spoolman component from a config entry."""
    _LOGGER.debug("__init__.async_setup_entry")

    coordinator = SpoolManCoordinator(hass, entry)
    # Platinum rule ``test-before-setup``: surface a transient connection
    # failure on first load so HA enters SETUP_RETRY instead of registering
    # entities against stale data.
    await coordinator.async_config_entry_first_refresh()

    # Platinum rule ``runtime-data``: typed per-entry runtime container.
    # Legacy classes still read ``hass.data[DOMAIN]`` (populated by the
    # coordinator) during the gradual migration.
    entry.runtime_data = SpoolmanRuntimeData(
        coordinator=coordinator,
        api=coordinator.spoolman_api,
        url=entry.data[CONF_URL],
    )

    # Clean up old location devices from previous versions
    await _async_remove_old_location_devices(hass, entry)

    # Entity pictures are inline now; drop the publicly served PNGs of
    # previous versions.
    await hass.async_add_executor_job(
        _remove_legacy_images, Path(hass.config.path(LEGACY_IMAGE_PATH))
    )

    # Clean up orphaned spool devices (deleted in Spoolman)
    if coordinator.data:
        await _async_cleanup_orphaned_spool_devices(hass, entry, coordinator)

    # Clean up orphaned extra field entities (after initial data load)
    if coordinator.data:
        await _async_cleanup_extra_field_entities(hass, entry, coordinator)

    # Register listener to cleanup extra fields and orphaned devices after coordinator updates
    def _cleanup_on_update() -> None:
        """Cleanup extra fields and orphaned devices on coordinator update."""
        hass.async_create_task(coordinator.async_cleanup_extra_fields())
        hass.async_create_task(
            _async_cleanup_orphaned_spool_devices(hass, entry, coordinator)
        )

    # Add listener that runs cleanup on every update
    entry.async_on_unload(coordinator.async_add_listener(_cleanup_on_update))

    # Reload the integration when options change (Platinum: dynamic-options).
    async def _async_options_updated(
        hass: HomeAssistant, updated_entry: SpoolmanConfigEntry
    ) -> None:
        """Reload integration after options-flow change so update_interval etc. take effect."""
        await hass.config_entries.async_reload(updated_entry.entry_id)

    entry.async_on_unload(entry.add_update_listener(_async_options_updated))

    # Register shutdown event to close aiohttp session
    async def _async_close_session(event: Event) -> None:
        """Close the API session on shutdown."""
        if DOMAIN in hass.data and SPOOLMAN_API_WRAPPER in hass.data[DOMAIN]:
            api = hass.data[DOMAIN][SPOOLMAN_API_WRAPPER]
            await api.close()

    entry.async_on_unload(
        hass.bus.async_listen_once("homeassistant_stop", _async_close_session)
    )

    await hass.config_entries.async_forward_entry_setups(entry, PLATFORMS)

    async def handle_spoolman_patch_spool(call: ServiceCall) -> None:
        spool_id = int(call.data["id"])
        data = {key: call.data[key] for key in call.data if key != "id"}
        _LOGGER.info(f"Patch spool called with id: {spool_id} and data: {data}")

        try:
            await coordinator.spoolman_api.patch_spool(spool_id, data)
            _LOGGER.debug(
                f"Requesting coordinator refresh after patching spool {spool_id}"
            )
            await coordinator.async_request_refresh()
        except Exception as e:
            _LOGGER.error(f"Failed to patch spool: {e}")
            raise HomeAssistantError(f"Failed to patch spool: {e}") from e

    async def handle_spoolman_use_spool_filament(call: ServiceCall) -> None:
        spool_id = int(call.data["id"])
        data = {key: call.data[key] for key in call.data if key != "id"}
        _LOGGER.info(f"Use spool filament called with id: {spool_id} and data: {data}")

        try:
            await coordinator.spoolman_api.use_spool_filament(spool_id, data)
            _LOGGER.debug(
                f"Requesting coordinator refresh after using filament from spool {spool_id}"
            )
            await coordinator.async_request_refresh()
        except Exception as e:
            _LOGGER.error(f"Failed to use filament: {e}")
            raise HomeAssistantError(f"Failed to use filament: {e}") from e

    hass.services.async_register(
        DOMAIN,
        SPOOLMAN_PATCH_SPOOL_SERVICENAME,
        handle_spoolman_patch_spool,
        schema=SchemaHelper.get_spoolman_patch_spool_schema(),
    )
    hass.services.async_register(
        DOMAIN,
        SPOOLMAN_USE_SPOOL_FILAMENT_SERVICENAME,
        handle_spoolman_use_spool_filament,
        schema=SchemaHelper.get_spoolman_use_spool_filament_schema(),
    )

    return True


async def async_unload_entry(hass: HomeAssistant, entry: SpoolmanConfigEntry) -> bool:
    """Unload a config entry."""
    _LOGGER.debug("__init__.async_unload_entry")
    # Unload all platforms
    unload_ok = await hass.config_entries.async_unload_platforms(entry, PLATFORMS)
    if unload_ok:
        # Close API session before removing data
        if DOMAIN in hass.data and SPOOLMAN_API_WRAPPER in hass.data[DOMAIN]:
            api = hass.data[DOMAIN][SPOOLMAN_API_WRAPPER]
            await api.close()
        hass.data.pop(DOMAIN, None)
    return unload_ok


async def async_get_data(hass: HomeAssistant) -> list[dict[str, Any]]:
    """Get the latest data from the Spoolman API."""
    _LOGGER.debug("__init__.async_get_data")
    api = hass.data[DOMAIN][SPOOLMAN_API_WRAPPER]
    return await api.get_spools({"allow_archived": False})  # type: ignore[no-any-return]


def _remove_legacy_images(image_dir: Path) -> None:
    """Delete the spool/filament PNGs older versions wrote to www/."""
    if not image_dir.is_dir():
        return
    for pattern in ("spool_*.png", "filament_*.png"):
        for image in image_dir.glob(pattern):
            image.unlink(missing_ok=True)
    try:
        image_dir.rmdir()
    except OSError:
        _LOGGER.debug("Keeping %s, it contains other files", image_dir)


async def _async_remove_old_location_devices(
    hass: HomeAssistant, entry: SpoolmanConfigEntry
) -> None:
    """Remove old location devices from previous integration versions.

    In earlier versions, this integration created devices for locations.
    These are now replaced with spool-based devices. This migration
    removes any orphaned location devices.
    """
    device_reg = dr.async_get(hass)
    devices = dr.async_entries_for_config_entry(device_reg, entry.entry_id)

    removed_count = 0
    for device in devices:
        # Location devices had identifiers like: (DOMAIN, url, "location_X")
        # Spool devices have identifiers like: (DOMAIN, url, "spool_X")
        for identifier in device.identifiers:
            if len(identifier) >= 3 and isinstance(identifier[2], str):
                if identifier[2].startswith("location_"):
                    _LOGGER.info(
                        f"Removing old location device: {device.name} ({identifier[2]})"
                    )
                    device_reg.async_remove_device(device.id)
                    removed_count += 1
                    break

    if removed_count > 0:
        _LOGGER.info(
            f"Migration complete: Removed {removed_count} old location device(s)"
        )


async def _async_cleanup_orphaned_spool_devices(
    hass: HomeAssistant,
    entry: SpoolmanConfigEntry,
    coordinator: SpoolManCoordinator,
) -> None:
    """Remove orphaned spool devices when spools are deleted from Spoolman.

    When a spool is deleted in Spoolman, the corresponding device in Home Assistant
    should be automatically removed to avoid cluttering the device registry.
    """
    if not coordinator.data:
        return

    device_reg = dr.async_get(hass)
    devices = dr.async_entries_for_config_entry(device_reg, entry.entry_id)

    spools = coordinator.data.get("spools", [])

    # Build a set of currently existing spool IDs
    current_spool_ids = {str(spool.get("id")) for spool in spools}

    current_url = entry.data[CONF_URL]

    removed_count = 0
    for device in devices:
        # Devices of a previous Spoolman address (the URL is part of the
        # identifier) are never updated again, whether spool or filament device.
        if _is_device_from_other_url(device, current_url):
            _LOGGER.info(f"Removing device of a previous Spoolman URL: {device.name}")
            device_reg.async_remove_device(device.id)
            removed_count += 1
            continue

        # Check if this is a spool device (identifiers contain "spool_")
        for identifier in device.identifiers:
            if len(identifier) >= 3 and isinstance(identifier[2], str):
                if identifier[2].startswith("spool_"):
                    # Extract spool ID from identifier (e.g., "spool_123" -> "123")
                    spool_id_str = identifier[2].replace("spool_", "")

                    # If this spool ID doesn't exist in Spoolman anymore, remove the device
                    if spool_id_str not in current_spool_ids:
                        _LOGGER.info(
                            f"Removing orphaned spool device: {device.name} (ID: {spool_id_str})"
                        )
                        device_reg.async_remove_device(device.id)
                        removed_count += 1
                        break

    if removed_count > 0:
        _LOGGER.info(
            f"Cleanup complete: Removed {removed_count} orphaned spool device(s)"
        )


def _is_device_from_other_url(device: dr.DeviceEntry, current_url: str) -> bool:
    """Return True if the device only belongs to a Spoolman URL other than current_url."""
    urls = {
        identifier[1]
        for identifier in device.identifiers
        if identifier[0] == DOMAIN and len(identifier) >= 3
    }
    return bool(urls) and current_url not in urls


async def async_remove_config_entry_device(
    hass: HomeAssistant, entry: SpoolmanConfigEntry, device: dr.DeviceEntry
) -> bool:
    """Allow deleting a device that belongs to a previous Spoolman address."""
    return _is_device_from_other_url(device, entry.data[CONF_URL])


async def _async_cleanup_extra_field_entities(
    hass: HomeAssistant,
    entry: SpoolmanConfigEntry,
    coordinator: SpoolManCoordinator,
) -> None:
    """Remove orphaned extra field entities when fields are deleted from Spoolman.

    When extra fields are removed from a spool in Spoolman, the corresponding
    sensor entities should be automatically removed from Home Assistant.
    """
    entity_reg = er.async_get(hass)
    entities = er.async_entries_for_config_entry(entity_reg, entry.entry_id)

    if not coordinator.data:
        return

    spools = coordinator.data.get("spools", [])

    # Build a set of currently existing extra field unique_ids
    current_extra_field_unique_ids = set()
    for spool in spools:
        spool_id = spool.get("id")
        extra_data = spool.get("extra", {})
        for field_key in extra_data:
            safe_field_key = field_key.lower().replace(" ", "_").replace("-", "_")
            unique_id = (
                f"spoolman_{entry.entry_id}_spool_{spool_id}_extra_{safe_field_key}"
            )
            current_extra_field_unique_ids.add(unique_id)

    removed_count = 0
    for entity in entities:
        # Check if this is an extra field entity (contains "_extra_" in unique_id)
        if entity.unique_id and "_extra_" in entity.unique_id:
            # If it's not in the current set, it should be removed
            if entity.unique_id not in current_extra_field_unique_ids:
                _LOGGER.info(
                    f"Removing orphaned extra field entity: {entity.entity_id} (unique_id: {entity.unique_id})"
                )
                entity_reg.async_remove(entity.entity_id)
                removed_count += 1

    if removed_count > 0:
        _LOGGER.info(
            f"Cleanup complete: Removed {removed_count} orphaned extra field entity/entities"
        )
