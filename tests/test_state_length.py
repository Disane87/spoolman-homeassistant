"""Long free-text values must not push a sensor past HA's 255-character state limit."""

from __future__ import annotations

from homeassistant.const import MAX_LENGTH_STATE_STATE
from homeassistant.core import HomeAssistant
from pytest_homeassistant_custom_component.common import MockConfigEntry

from custom_components.spoolman.const import DOMAIN
from custom_components.spoolman.helpers.state_length import (
    ELLIPSIS,
    cap_state_length,
)


def test_cap_state_length_leaves_short_and_non_string_values() -> None:
    """Short strings, exact-limit strings and non-strings pass through unchanged."""
    exact = "x" * MAX_LENGTH_STATE_STATE
    assert cap_state_length("Used for benchies") == "Used for benchies"
    assert cap_state_length(exact) == exact
    assert cap_state_length(42) == 42
    assert cap_state_length(None) is None


def test_cap_state_length_shortens_long_strings() -> None:
    """A string over the limit is cut to exactly the limit, ending with an ellipsis."""
    capped = cap_state_length("y" * (MAX_LENGTH_STATE_STATE + 50))
    assert len(capped) == MAX_LENGTH_STATE_STATE
    assert capped.endswith(ELLIPSIS)


async def test_long_spool_comment_keeps_sensor_state(
    hass: HomeAssistant,
    setup_integration: MockConfigEntry,
    spools_data: list[dict],
    filaments_data: list[dict],
    locations_data: list[str],
) -> None:
    """A 300-character comment gives a capped comment state, not ``unknown``.

    The main spool sensor keeps the full comment as an attribute.
    """
    long_comment = " ".join(["Weighed 543 g with the reel."] * 11)  # 318 characters
    assert len(long_comment) > MAX_LENGTH_STATE_STATE
    spools = [
        {**s, "filament": {**s["filament"]}}
        for s in spools_data
        if not s.get("archived")
    ]
    spools[0]["comment"] = long_comment
    hass.data[DOMAIN]["coordinator"].async_set_updated_data(
        {
            "spools": spools,
            "filaments": filaments_data,
            "locations": locations_data,
            "extra_fields": {"spool": []},
        }
    )
    await hass.async_block_till_done()

    spool_id = spools[0]["id"]
    state = hass.states.get(f"sensor.spoolman_spool_{spool_id}_comment")
    assert state is not None
    assert state.state != "unknown"
    assert len(state.state) == MAX_LENGTH_STATE_STATE
    assert state.state.endswith(ELLIPSIS)
    assert long_comment.startswith(state.state[: -len(ELLIPSIS)])

    main = hass.states.get(f"sensor.spoolman_spool_{spool_id}")
    assert main.attributes["comment"] == long_comment
