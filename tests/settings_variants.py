"""The FR-21 variants as the reference spreadsheet records them (Story 3.2; AD-17).

Each variant names the case before a settings change and the case after it, the setting
that differs and the values the change affects with the column that holds each in the
workbook. Every number, series and setting is read from the workbook through
`reference/answer_key_reader.py`, so no expected value stands in a test.
"""

from typing import NamedTuple

import answer_key_reader as reader

from forecasting import settings_change as change
from forecasting.settings import ForecastSettings
from forecasting.weeks import Week


class Variant(NamedTuple):
    name: str
    before: str
    after: str
    setting: str
    values: tuple


VARIANTS = (
    Variant(
        "method", "E1", "E2", change.METHOD, ((change.BASE_FORECAST, "base_forecast"),)
    ),
    Variant(
        "window",
        "E1",
        "FR-21 a",
        change.WINDOW,
        ((change.BASE_FORECAST, "base_forecast"),),
    ),
    Variant(
        "smoothing_factor",
        "E2",
        "FR-21 b",
        change.SMOOTHING_FACTOR,
        ((change.BASE_FORECAST, "base_forecast"),),
    ),
    Variant(
        "scenario_percentage",
        "E3",
        "FR-21 c",
        change.SCENARIO_PERCENTAGE,
        ((change.OPTIMISTIC, "optimistic"), (change.PESSIMISTIC, "pessimistic")),
    ),
    Variant(
        "safety_margin",
        "E4",
        "FR-21 d",
        change.SAFETY_MARGIN,
        ((change.SUGGESTED_ORDER_QUANTITY, "suggested_order_quantity"),),
    ),
    Variant(
        "unusual_weeks",
        "E8 (included)",
        "E8 (excluded)",
        change.UNUSUAL_WEEKS,
        ((change.BASE_FORECAST, "base_forecast"),),
    ),
)


def case(name):
    """The row of the workbook's `cases` sheet with this name, such as «FR-21 a»."""
    (row,) = [row for row in reader.cases() if row["case"] == name]
    return row


def settings_of(row):
    return ForecastSettings(
        method=row["method"],
        window=row["window"],
        smoothing_factor=row["smoothing_factor"],
        unusual_weeks_included=row["unusual_weeks_setting"] == "included",
        scenario_percentage=row["scenario_percentage"],
        safety_margin=row["safety_margin"],
    )


def core_weeks(row):
    return [Week(week.units_sold, week.stockout) for week in row["sales"]]


def units_of(row):
    return tuple(week.units_sold for week in row["sales"])


def stockouts_of(row):
    return tuple(
        position for position, week in enumerate(row["sales"], start=1) if week.stockout
    )
