"""Entity and device names follow the Home Assistant language (#930)."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from homeassistant.core import HomeAssistant
from homeassistant.helpers import device_registry as dr

COMPONENT_DIR = Path(__file__).parent.parent / "custom_components" / "spoolman"


async def test_dutch_entity_and_device_names(
    hass: HomeAssistant, config_entry: Any, mock_spoolman_api: Any
) -> None:
    """With HA set to Dutch, entity and device names come from nl.json."""
    hass.config.language = "nl"
    config_entry.add_to_hass(hass)
    assert await hass.config_entries.async_setup(config_entry.entry_id)
    await hass.async_block_till_done()

    def friendly_name(entity_id: str) -> str:
        state = hass.states.get(entity_id)
        assert state is not None
        return str(state.attributes["friendly_name"])

    spool = "Bambu Lab PLA Basic PLA"
    assert friendly_name("sensor.spoolman_spool_1") == spool
    assert (
        friendly_name("sensor.spoolman_spool_1_flow_rate")
        == f"{spool} Doorstroomsnelheid"
    )
    assert friendly_name("sensor.spoolman_spool_1_used_weight") == (
        f"{spool} Gebruikt gewicht"
    )
    assert friendly_name("sensor.spoolman_spool_1_extra_internal_id") == (
        f"{spool} Extra Internal ID"
    )
    assert friendly_name("binary_sensor.spoolman_spool_1_low_filament") == (
        f"{spool} Filament bijna op"
    )
    assert friendly_name("select.spoolman_spool_1_location") == f"{spool} Locatie"

    device_names = {
        device.name
        for device in dr.async_entries_for_config_entry(
            dr.async_get(hass), config_entry.entry_id
        )
    }
    assert {"Filament", "Locatie: Shelf A"} <= device_names


def test_translation_files_cover_strings() -> None:
    """Every entity/device key in strings.json exists in en.json and nl.json."""
    strings = json.loads((COMPONENT_DIR / "strings.json").read_text())
    for language in ("en", "nl"):
        translated = json.loads(
            (COMPONENT_DIR / "translations" / f"{language}.json").read_text()
        )
        assert translated["device"].keys() == strings["device"].keys(), language
        for platform, keys in strings["entity"].items():
            assert translated["entity"][platform].keys() == keys.keys(), (
                language,
                platform,
            )
