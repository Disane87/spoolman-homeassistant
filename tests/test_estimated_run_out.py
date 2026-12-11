"""Tests for the Spoolman estimated run out sensor."""

from __future__ import annotations

from datetime import datetime

from homeassistant.core import HomeAssistant
from homeassistant.util import dt as dt_util
from pytest_homeassistant_custom_component.common import MockConfigEntry

from custom_components.spoolman.sensors.spool_estimated_run_out import (
    SpoolEstimatedRunOut,
)


async def test_estimated_runout_is_timezone_aware(
    hass: HomeAssistant, setup_integration: MockConfigEntry
) -> None:
    """The run out timestamp carries a UTC offset, as timestamp sensors require."""
    hass.states.async_set("sensor.spoolman_spool_1_flow_rate", "10")

    sensor = SpoolEstimatedRunOut.__new__(SpoolEstimatedRunOut)
    sensor.hass = hass
    sensor._spool = {"id": 1, "remaining_weight": 500}
    sensor._flow_rate_entity_id = "sensor.spoolman_spool_1_flow_rate"

    value = datetime.fromisoformat(sensor.state)
    assert value.tzinfo is not None
    # 500 g at 10 g/h = 50 hours from now
    hours = (value - dt_util.now()).total_seconds() / 3600
    assert 49.9 < hours <= 50
