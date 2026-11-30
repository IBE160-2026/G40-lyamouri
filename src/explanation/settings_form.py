"""The wording of Innstillinger (AD-4; FR-20, UX-DR11, UX-DR38, UX-DR40).

Labels, units, the choices and the refusals are the Message Catalogue's and UX-DR11's.
The refusals for a decimal in a whole-number setting, a second decimal in the smoothing
factor and an unknown choice are not in the catalogue, so this story wrote them under the
UX copy rules and added them to EXPERIENCE.md. The numbers come from `forecasting/display.py`
(AD-3). Only the standard library and `forecasting/` are imported (AD-1).
"""

from forecasting import display
from forecasting import settings as defaults

TITLE = "Innstillinger"
SAVE = "Lagre"
CANCEL = "Avbryt"
OPEN_BUTTON = "Endre innstillinger"
KEPT = "Den forrige verdien er beholdt."

METHOD_LABEL = "Prognosemetode"
METHOD_OPTIONS = (
    (defaults.MOVING_AVERAGE, "Glidende gjennomsnitt"),
    (defaults.EXPONENTIAL_SMOOTHING, "Eksponentiell glatting"),
)
UNUSUAL_LABEL = "Uvanlige uker"
INCLUDED = "included"
EXCLUDED = "excluded"
UNUSUAL_OPTIONS = ((INCLUDED, "Tas med"), (EXCLUDED, "Holdes utenfor"))

WINDOW = "window"
SMOOTHING_FACTOR = "smoothing_factor"
SCENARIO_PERCENTAGE = "scenario_percentage"
SAFETY_MARGIN = "safety_margin"
LABELS = {
    WINDOW: "Vindu",
    SMOOTHING_FACTOR: "Glattingsfaktor",
    SCENARIO_PERCENTAGE: "Scenarioprosent",
    SAFETY_MARGIN: "Sikkerhetsmargin",
}
UNITS = {WINDOW: "uker", SCENARIO_PERCENTAGE: "%", SAFETY_MARGIN: "%"}
RANGES = {
    WINDOW: defaults.WINDOW,
    SMOOTHING_FACTOR: defaults.SMOOTHING_FACTOR,
    SCENARIO_PERCENTAGE: defaults.SCENARIO_PERCENTAGE,
    SAFETY_MARGIN: defaults.SAFETY_MARGIN,
}
# The method that uses each setting, and the text of the setting that the other method leaves unused.
USED_BY = {
    WINDOW: defaults.MOVING_AVERAGE,
    SMOOTHING_FACTOR: defaults.EXPONENTIAL_SMOOTHING,
}
NOT_IN_USE = {
    WINDOW: "Ikke i bruk med eksponentiell glatting.",
    SMOOTHING_FACTOR: "Ikke i bruk med glidende gjennomsnitt.",
}

NOT_A_NUMBER = f"Skriv et tall, for eksempel 10 eller 0,3. {KEPT}"
UNKNOWN_CHOICE = f"Velg ett av alternativene. {KEPT}"


def _number(name, value):
    """A bound of a range as the settings page writes it: one decimal for the smoothing
    factor, a whole number for the others."""
    if name == SMOOTHING_FACTOR:
        return display.one_decimal(value)
    return display.whole_number(value)


def range_hint(name):
    """The allowed values beside a field, for example «2–12 uker» or «0,1–0,9»."""
    bounds = RANGES[name]
    text = f"{_number(name, bounds.minimum)}–{_number(name, bounds.maximum)}"
    unit = UNITS.get(name)
    if unit == "%":
        return f"{text}{display.NO_BREAK_SPACE}%"
    return f"{text} {unit}" if unit else text


def out_of_range(name):
    """«Sikkerhetsmargin må være mellom 0 og 100 %. Den forrige verdien er beholdt.» (FR-20)."""
    bounds = RANGES[name]
    low, high = _number(name, bounds.minimum), _number(name, bounds.maximum)
    unit = UNITS.get(name)
    ending = f"{display.NO_BREAK_SPACE}%" if unit == "%" else f" {unit}" if unit else ""
    return f"{LABELS[name]} må være mellom {low} og {high}{ending}. {KEPT}"


def too_many_decimals(name):
    """The refusal of a decimal that the setting cannot have, with an example (Story 3.1)."""
    if name == SMOOTHING_FACTOR:
        return f"{LABELS[name]} kan ha én desimal, for eksempel 0,3. {KEPT}"
    if name == WINDOW:
        return f"{LABELS[name]} må være et helt antall uker, for eksempel 3. {KEPT}"
    return f"{LABELS[name]} må være et helt tall, for eksempel 10. {KEPT}"
