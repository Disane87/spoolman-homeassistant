"""Tests for the Spoolman low-filament binary sensor."""

from __future__ import annotations

from homeassistant.core import HomeAssistant
from pytest_homeassistant_custom_component.common import MockConfigEntry

from custom_components.spoolman.binary_sensor import SpoolLowFilament


async def test_low_filament_off_when_mostly_full(
    hass: HomeAssistant, setup_integration: MockConfigEntry
) -> None:
    """Spool 1 has 25% used (75% remaining), warning threshold 75 → off (#920)."""
    state = hass.states.get("binary_sensor.spoolman_spool_1_low_filament")
    assert state is not None
    assert state.state == "off"
    assert state.attributes["remaining_percentage"] == 75.0
    assert state.attributes["threshold"] == 75


def _low_filament_state(threshold: int, used_weight: float, weight: float) -> bool:
    """Run the state calculation for one spool without setting up an entry."""
    sensor = SpoolLowFilament.__new__(SpoolLowFilament)
    sensor._threshold = threshold
    sensor._calculate_state(
        {"used_weight": used_weight, "filament": {"weight": weight}}
    )
    return sensor._attr_is_on


def test_low_filament_uses_percent_used_like_threshold_event() -> None:
    """The warning threshold means percent used, as in check_for_threshold (#920)."""
    # 66.5% remaining = 33.5% used: below the 75% warning threshold → off
    assert _low_filament_state(75, 335, 1000) is False
    # exactly 75% used (25% remaining) → on, inclusive like the event
    assert _low_filament_state(75, 750, 1000) is True
    # 90% used → on
    assert _low_filament_state(75, 900, 1000) is True
    # nothing used → off
    assert _low_filament_state(75, 0, 1000) is False


async def test_low_filament_off_when_no_weight_data(
    hass: HomeAssistant, setup_integration: MockConfigEntry
) -> None:
    """Spool 2 has no filament weight → off, error attribute set."""
    state = hass.states.get("binary_sensor.spoolman_spool_2_low_filament")
    assert state is not None
    assert state.state == "off"
    assert "error" in state.attributes
