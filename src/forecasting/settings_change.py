"""What a settings change did to one product (FR-21; AD-2, AD-3).

`changed_settings` names the settings that differ between two sets of settings, and
`describe_settings_change` compares the same product's result before and after the change
and gives, for each changed setting, the value it affects (the table in FR-21): the base
forecast for the method, the window, the smoothing factor and the unusual weeks, the
optimistic and the pessimistic scenario for the scenario percentage, and the suggested
order quantity for the safety margin. It returns numbers only, no text and no formatting
(AD-3, AD-4): `explanation/` words the lines. Only the standard library and the modules of
`forecasting/` are imported (AD-1).
"""

from dataclasses import dataclass

from forecasting import display
from forecasting.rounding import round_for_display

METHOD = "method"
WINDOW = "window"
SMOOTHING_FACTOR = "smoothing_factor"
SCENARIO_PERCENTAGE = "scenario_percentage"
SAFETY_MARGIN = "safety_margin"
UNUSUAL_WEEKS = "unusual_weeks"
# The settings in the order of Innstillinger, which is the order they are named in.
SETTINGS = (
    METHOD,
    WINDOW,
    SMOOTHING_FACTOR,
    SCENARIO_PERCENTAGE,
    SAFETY_MARGIN,
    UNUSUAL_WEEKS,
)

BASE_FORECAST = "base_forecast"
OPTIMISTIC = "optimistic"
PESSIMISTIC = "pessimistic"
SUGGESTED_ORDER_QUANTITY = "suggested_order_quantity"
# The affected values in the order they are shown, and the decimals each is shown with
# (R-9). The scenarios are week 1's: weeks 2 and 3 repeat it until FR-9 (Epic 5).
VALUES = (BASE_FORECAST, OPTIMISTIC, PESSIMISTIC, SUGGESTED_ORDER_QUANTITY)
DECIMALS = {
    BASE_FORECAST: display.FORECAST_DECIMALS,
    OPTIMISTIC: display.FORECAST_DECIMALS,
    PESSIMISTIC: display.FORECAST_DECIMALS,
    SUGGESTED_ORDER_QUANTITY: display.WHOLE_NUMBER_DECIMALS,
}
# FR-21: the value that each setting changes. An indirect effect, such as the order
# quantity after a new method, is not listed: the product screen shows it.
AFFECTS = {
    METHOD: (BASE_FORECAST,),
    WINDOW: (BASE_FORECAST,),
    SMOOTHING_FACTOR: (BASE_FORECAST,),
    SCENARIO_PERCENTAGE: (OPTIMISTIC, PESSIMISTIC),
    SAFETY_MARGIN: (SUGGESTED_ORDER_QUANTITY,),
    UNUSUAL_WEEKS: (BASE_FORECAST,),
}


@dataclass(frozen=True)
class ChangedSetting:
    """A setting that differs, with its new value: the method's code, a whole number, the
    smoothing factor as it is, or True when unusual weeks are included."""

    name: str
    value: object


@dataclass(frozen=True)
class AffectedValue:
    """One value of the product before and after the change, or None where the product has
    no such value (no forecast). `unchanged` means the same as displayed (R-9): 14,3 and
    14,3 are unchanged even if the unrounded values differ."""

    name: str
    before: float | int | None
    after: float | int | None
    unchanged: bool


@dataclass(frozen=True)
class SettingsChange:
    """The changed settings and the values they affect, each value once."""

    changed: tuple[ChangedSetting, ...]
    values: tuple[AffectedValue, ...]


def _setting_values(settings):
    # The smoothing factor is compared as a float: a stored Decimal 0.3 is not equal to the
    # float 0.3, and the factor has one decimal, so no real difference is lost.
    return {
        METHOD: settings.method,
        WINDOW: settings.window,
        SMOOTHING_FACTOR: float(settings.smoothing_factor),
        SCENARIO_PERCENTAGE: settings.scenario_percentage,
        SAFETY_MARGIN: settings.safety_margin,
        UNUSUAL_WEEKS: settings.unusual_weeks_included,
    }


def changed_settings(before, after):
    """The settings that differ between two `ForecastSettings`, in the order of
    Innstillinger, each with its new value (FR-21). Nothing differs: an empty tuple."""
    old, new = _setting_values(before), _setting_values(after)
    new_values = {
        METHOD: after.method,
        WINDOW: after.window,
        SMOOTHING_FACTOR: after.smoothing_factor,
        SCENARIO_PERCENTAGE: after.scenario_percentage,
        SAFETY_MARGIN: after.safety_margin,
        UNUSUAL_WEEKS: after.unusual_weeks_included,
    }
    return tuple(
        ChangedSetting(name, new_values[name])
        for name in SETTINGS
        if old[name] != new[name]
    )


def _value_of(result, name):
    """The result's value, or None when it has none: no forecast means no scenario and no
    order quantity (FR-8)."""
    if name == BASE_FORECAST:
        return result.base_forecast
    if name == SUGGESTED_ORDER_QUANTITY:
        return result.suggested_order_quantity
    if result.scenarios is None:
        return None
    week_1 = result.scenarios[0]
    return week_1.optimistic if name == OPTIMISTIC else week_1.pessimistic


def _same_as_displayed(name, before, after):
    if before is None or after is None:
        return before is after
    decimals = DECIMALS[name]
    return round_for_display(before, decimals) == round_for_display(after, decimals)


def describe_settings_change(before, after):
    """Compare one product's two `ProductResult`s, calculated with the settings before and
    after a change, and give the changed settings and the values they affect (FR-21, AD-2).

    A value that a change removes or gives has None on one side. A change that affects a
    value without changing it, such as unusual weeks for a product that has none, still
    lists the value, as unchanged.
    """
    changed = changed_settings(before.settings, after.settings)
    affected = {value for change in changed for value in AFFECTS[change.name]}
    values = tuple(
        AffectedValue(
            name,
            _value_of(before, name),
            _value_of(after, name),
            _same_as_displayed(name, _value_of(before, name), _value_of(after, name)),
        )
        for name in VALUES
        if name in affected
    )
    return SettingsChange(changed=changed, values=values)
