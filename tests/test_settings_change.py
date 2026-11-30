"""What a settings change did to one product, in the core (Story 3.2).

FR-21, AD-2, AD-3, AD-17. The expected values of the six FR-21 variants are read from the
reference spreadsheet, where Story 1.5 records them as calculated by hand, so that neither
these tests nor the calculation code hold an expected value.
"""

from decimal import Decimal

import pytest
from settings_variants import VARIANTS, case, core_weeks, settings_of

from forecasting import settings_change as change
from forecasting.forecast import forecast_product
from forecasting.settings import ForecastSettings
from forecasting.weeks import Week

TOLERANCE = 0.0005
E1 = case("E1")


def result_of(row, settings=None):
    return forecast_product(
        core_weeks(row), row["stock_on_hand"], settings or settings_of(row)
    )


def described(before_case, after_case):
    return change.describe_settings_change(
        result_of(case(before_case)), result_of(case(after_case))
    )


@pytest.mark.parametrize("variant", VARIANTS, ids=lambda variant: variant.name)
def test_each_fr_21_variant_changes_the_value_the_spreadsheet_records(variant):
    """FR-21, AD-17: changing the setting for the product it affects changes the affected
    value, from the old value to the new one of the workbook."""
    before_row, after_row = case(variant.before), case(variant.after)

    result = described(variant.before, variant.after)

    assert [setting.name for setting in result.changed] == [variant.setting]
    assert [value.name for value in result.values] == [
        name for name, _ in variant.values
    ]
    for value, (_, column) in zip(result.values, variant.values, strict=True):
        assert value.before == pytest.approx(before_row[column], abs=TOLERANCE)
        assert value.after == pytest.approx(after_row[column], abs=TOLERANCE)
        assert not value.unchanged


def test_a_changed_setting_carries_its_new_value():
    """FR-21: the changed setting carries its new value, from the spreadsheet's later case."""
    new_values = {
        change.METHOD: case("E2")["method"],
        change.WINDOW: case("FR-21 a")["window"],
        change.SMOOTHING_FACTOR: case("FR-21 b")["smoothing_factor"],
        change.SCENARIO_PERCENTAGE: case("FR-21 c")["scenario_percentage"],
        change.SAFETY_MARGIN: case("FR-21 d")["safety_margin"],
        change.UNUSUAL_WEEKS: False,
    }
    for variant in VARIANTS:
        (changed,) = described(variant.before, variant.after).changed
        assert changed.name == variant.setting
        expected = new_values[variant.setting]
        if isinstance(expected, str | bool):
            assert changed.value == expected
        else:
            assert float(changed.value) == pytest.approx(float(expected))


def test_a_change_that_removes_the_forecast_gives_none_after():
    """FR-21: a window longer than the calculation weeks leaves no forecast, and the missing
    value is None, for the base forecast in both directions."""
    long_window = ForecastSettings(window=12)

    removed = change.describe_settings_change(result_of(E1), result_of(E1, long_window))
    given = change.describe_settings_change(result_of(E1, long_window), result_of(E1))

    (base,) = removed.values
    assert (base.before, base.after) == (
        pytest.approx(E1["base_forecast"], abs=TOLERANCE),
        None,
    )
    assert not base.unchanged
    (base,) = given.values
    assert (base.before, base.after) == (
        None,
        pytest.approx(E1["base_forecast"], abs=TOLERANCE),
    )
    assert not base.unchanged


def test_no_forecast_on_either_side_gives_no_scenario_and_no_quantity():
    """FR-8, FR-21: a product without a forecast has no scenario and no order quantity, so
    each is None on both sides and counts as unchanged."""
    few = [Week(5, False), Week(6, False)]
    before = forecast_product(few, 3, ForecastSettings())
    after = forecast_product(
        few, 3, ForecastSettings(scenario_percentage=20, safety_margin=50)
    )

    result = change.describe_settings_change(before, after)

    assert [value.name for value in result.values] == [
        change.OPTIMISTIC,
        change.PESSIMISTIC,
        change.SUGGESTED_ORDER_QUANTITY,
    ]
    assert all(
        (value.before, value.after, value.unchanged) == (None, None, True)
        for value in result.values
    )


def test_a_value_that_is_the_same_as_displayed_is_unchanged_even_if_the_numbers_differ():
    """FR-21, R-9: with the weeks 14, 14, 14 and 15, a window of 3 gives 14.333 and a window of
    4 gives 14.25. Both are shown as 14,3, so the base forecast is «uendret»; with a fifth
    week of 20 the two windows show other numbers and the value is not."""
    weeks = [Week(units, False) for units in (14, 14, 14, 15)]

    def result_of_window(window):
        return forecast_product(weeks, 0, ForecastSettings(window=window))

    same = change.describe_settings_change(result_of_window(3), result_of_window(4))
    (base,) = same.values
    assert base.before != base.after
    assert base.unchanged

    weeks.append(Week(20, False))
    other = change.describe_settings_change(result_of_window(3), result_of_window(4))
    (base,) = other.values
    assert not base.unchanged


def test_several_changed_settings_give_each_affected_value_once_in_the_fixed_order():
    """FR-21: the union of the affected values, each once, in the order of the table, and
    the changed settings in the order of Innstillinger."""
    before = result_of(E1)
    after = result_of(
        E1,
        ForecastSettings(
            window=4,
            safety_margin=50,
            scenario_percentage=20,
            unusual_weeks_included=False,
        ),
    )

    result = change.describe_settings_change(before, after)

    assert [setting.name for setting in result.changed] == [
        change.WINDOW,
        change.SCENARIO_PERCENTAGE,
        change.SAFETY_MARGIN,
        change.UNUSUAL_WEEKS,
    ]
    assert [value.name for value in result.values] == [
        change.BASE_FORECAST,
        change.OPTIMISTIC,
        change.PESSIMISTIC,
        change.SUGGESTED_ORDER_QUANTITY,
    ]


def test_equal_settings_change_nothing_and_list_nothing():
    """FR-21: the same settings give no changed setting and no value."""
    result = change.describe_settings_change(result_of(E1), result_of(E1))

    assert result.changed == ()
    assert result.values == ()


def test_a_stored_decimal_factor_is_not_a_change_from_the_same_float():
    """FR-20, FR-21: the factor as the database gives it (Decimal 0.3) and as a float
    (0.3) are the same setting; 0.3 and 0.5 are not."""
    decimal_settings = ForecastSettings(smoothing_factor=Decimal("0.3"))
    float_settings = ForecastSettings(smoothing_factor=0.3)

    assert change.changed_settings(decimal_settings, float_settings) == ()
    (changed,) = change.changed_settings(
        decimal_settings, ForecastSettings(smoothing_factor=Decimal("0.5"))
    )
    assert (changed.name, changed.value) == (change.SMOOTHING_FACTOR, Decimal("0.5"))


def test_every_setting_has_an_affected_value_and_every_value_a_decimal_count():
    """FR-21, AD-3: no setting is left without the value it affects, and no value without
    the decimals it is compared with."""
    assert set(change.AFFECTS) == set(change.SETTINGS)
    assert {value for values in change.AFFECTS.values() for value in values} == set(
        change.VALUES
    )
    assert set(change.DECIMALS) == set(change.VALUES)
