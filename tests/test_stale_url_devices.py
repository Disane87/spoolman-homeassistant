"""Devices left behind by a previous Spoolman URL can be cleaned up and deleted."""

from __future__ import annotations

from homeassistant.core import HomeAssistant
from homeassistant.helpers import device_registry as dr
from pytest_homeassistant_custom_component.common import MockConfigEntry

from custom_components.spoolman.const import DOMAIN

from .const import MOCK_URL

OLD_URL = "http://old-spoolman.local:7912"


def _find(
    hass: HomeAssistant, entry: MockConfigEntry, name: str
) -> dr.DeviceEntry | None:
    for device in dr.async_entries_for_config_entry(dr.async_get(hass), entry.entry_id):
        if any(i[1] == MOCK_URL and i[2] == name for i in device.identifiers):
            return device
    return None


def _add_device(
    hass: HomeAssistant, entry: MockConfigEntry, url: str, name: str
) -> dr.DeviceEntry:
    return dr.async_get(hass).async_get_or_create(
        config_entry_id=entry.entry_id,
        identifiers={(DOMAIN, url, name)},  # type: ignore[arg-type]
    )


async def test_devices_of_previous_url_are_removed_on_setup(
    hass: HomeAssistant, config_entry: MockConfigEntry, mock_spoolman_api
) -> None:
    """Spool and Filaments devices of an old URL are cleaned up; current ones stay."""
    config_entry.add_to_hass(hass)
    old_spool = _add_device(hass, config_entry, OLD_URL, "spool_1")
    old_filaments = _add_device(hass, config_entry, OLD_URL, "Filaments")

    assert await hass.config_entries.async_setup(config_entry.entry_id)
    await hass.async_block_till_done()

    registry = dr.async_get(hass)
    assert registry.async_get(old_spool.id) is None
    assert registry.async_get(old_filaments.id) is None
    assert _find(hass, config_entry, "spool_1") is not None


async def test_remove_config_entry_device_only_allows_previous_url(
    hass: HomeAssistant, setup_integration: MockConfigEntry
) -> None:
    """The UI may delete devices of an old URL but not those of the current one."""
    entry = setup_integration
    from custom_components.spoolman import async_remove_config_entry_device

    current = _find(hass, entry, "spool_1")
    assert current is not None
    old = _add_device(hass, entry, OLD_URL, "Filaments")

    assert await async_remove_config_entry_device(hass, entry, old) is True
    assert await async_remove_config_entry_device(hass, entry, current) is False
