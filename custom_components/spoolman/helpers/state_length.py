"""Keep text sensor states within Home Assistant's state length limit."""

from typing import Any

from homeassistant.const import MAX_LENGTH_STATE_STATE

ELLIPSIS = "…"


def cap_state_length(value: Any) -> Any:
    """Shorten a string state that would exceed Home Assistant's limit.

    Home Assistant refuses states longer than ``MAX_LENGTH_STATE_STATE``
    (255) characters: the entity falls back to ``unknown`` and an ERROR is
    logged on every update. Free-text Spoolman fields such as a spool's
    comment or a text extra field have no such limit, so a long one would
    make the sensor useless. Cut it to the limit, ending with an ellipsis.
    The full text stays available as the ``comment`` attribute of the main
    spool sensor. Values that are not strings are returned unchanged.
    """
    if isinstance(value, str) and len(value) > MAX_LENGTH_STATE_STATE:
        return value[: MAX_LENGTH_STATE_STATE - len(ELLIPSIS)] + ELLIPSIS
    return value
