"""The settings from before a save, kept for the confirmation (FR-21; AD-2, AD-10).

After «Lagre» the user is sent to the page they came from, and that page compares the
product with the settings before and after. The only thing that waits for it is the
settings from before the save, in the session: inputs, never a result (AD-2). The page
takes them out when it shows the confirmation, so it is shown once. The first save since the
last display keeps its «before», so that a second save, for example a double click,
confirms the whole change. A note that is older than `MAX_AGE_SECONDS`, or that cannot be
read, is dropped without an error.
"""

import time
from decimal import Decimal

from forecasting import settings as defaults
from forecasting.forecast import check_settings

KEY = "settings_before"
MAX_AGE_SECONDS = 600


def _as_dict(settings):
    """The settings as the session can hold them: no Decimal, which JSON cannot write."""
    return {
        "method": settings.method,
        "window": settings.window,
        "smoothing_factor": str(settings.smoothing_factor),
        "unusual_weeks_included": settings.unusual_weeks_included,
        "scenario_percentage": settings.scenario_percentage,
        "safety_margin": settings.safety_margin,
    }


def _read(note, now):
    """The `ForecastSettings` of a note, or None when it is stale or cannot be read."""
    try:
        if not 0 <= now - note["at"] <= MAX_AGE_SECONDS:
            return None
        values = note["settings"]
        settings = defaults.ForecastSettings(
            method=values["method"],
            window=values["window"],
            smoothing_factor=Decimal(values["smoothing_factor"]),
            unusual_weeks_included=values["unusual_weeks_included"],
            scenario_percentage=values["scenario_percentage"],
            safety_margin=values["safety_margin"],
        )
        if not isinstance(settings.unusual_weeks_included, bool):
            return None
        check_settings(settings)
    except (KeyError, TypeError, ValueError, ArithmeticError):
        return None
    return settings


def remember(session, settings, now=None):
    """Keep `settings`, those in force before a save, unless an earlier save has not been
    confirmed yet: then that one's «before» stays."""
    now = time.time() if now is None else now
    if KEY in session and _read(session[KEY], now) is not None:
        return
    session[KEY] = {"at": now, "settings": _as_dict(settings)}


def take(session, now=None):
    """The settings from before the last save as `ForecastSettings`, or None, and forget
    them: a confirmation is shown once."""
    now = time.time() if now is None else now
    note = session.pop(KEY, None)
    return None if note is None else _read(note, now)
