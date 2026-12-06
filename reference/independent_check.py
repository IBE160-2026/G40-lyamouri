"""An independent control of the forecasting rules R-1 to R-4, R-6 to R-11 (Improvement 2, G1; DR-3, AD-17).

The control is written from the wording of the PRD, with the standard library only. It imports nothing
from `forecasting`, `web` or `explanation`, and it uses exact fractions instead of floats, so a
floating-point slip in the core cannot hide in it. It is independent in code, not in interpretation:
both the core and this script were written by the same group from the same PRD text, so a rule that
both read wrongly would pass both. The reference spreadsheet, whose values were derived by hand, is
the answer key, and this script is checked against it too.

Run `uv run python reference/independent_check.py` to compare every case of
`reference/reference-examples.xlsx` with this control (it needs openpyxl, through
`answer_key_reader.py`, but the control itself does not).
"""

import math
import sys
from fractions import Fraction
from typing import NamedTuple

# R-10: the baseline looks at this many earlier valid weeks, and a week is unusual above this multiple.
BASELINE_COUNT = 3
OUTLIER_MULTIPLE = 2
# R-6: at least this many valid weeks are needed for a forecast.
MINIMUM_VALID = 3
# R-9: the value is rounded to this many decimals before it is rounded up or shown.
DECIMALS = 6
# The calculated numbers of a case match the recorded ones when they differ by less than this.
TOLERANCE = 0.0005

NORMAL, UNUSUAL, SHIFT = "normal", "unusual", "shift"
MOVING_AVERAGE = "moving_average"
EXPONENTIAL_SMOOTHING = "exponential_smoothing"


class Outcome(NamedTuple):
    """What the control finds for one product. Positions count from 1 for the oldest week."""

    valid: tuple
    unusual: tuple
    level_shift: tuple
    calculation: tuple
    levels: tuple
    base: Fraction | None
    optimistic: Fraction | None
    pessimistic: Fraction | None
    order_unrounded: Fraction | None
    order_quantity: int | None


def parse_series(text):
    """Return the weeks of a series such as «12, 15, S, S2» as (units, stockout) pairs."""
    weeks = []
    for token in (part.strip() for part in text.split(",")):
        if token[:1] == "S":
            weeks.append((int(token[1:] or 0), True))
        else:
            weeks.append((int(token), False))
    return weeks


def median_of_three(values):
    """The middle one of three whole numbers, found by sorting (R-10)."""
    return sorted(values)[1]


def classify(weeks):
    """Return (valid, unusual, level_shift) positions after R-1, R-10 and R-11.

    R-1: every week that is not a stockout week is valid. R-10: the valid weeks are read once, in time
    order. The baseline of a week is the median of the 3 most recent earlier valid weeks that are not
    unusual weeks (level-shift weeks count). With fewer than 3 such weeks the week is not checked, with a
    baseline of 0 it is not unusual, and otherwise it is unusual when its sales are more than 2 times the
    baseline. R-11: when a week becomes unusual and the two valid weeks just before it are unusual too,
    the three become level-shift weeks at once.
    """
    status = {}  # position -> NORMAL, UNUSUAL or SHIFT, for the valid weeks read so far
    order = []  # the valid positions read so far
    for position, (units, stockout) in enumerate(weeks, start=1):
        if stockout:
            continue
        usable = [p for p in order if status[p] != UNUSUAL]
        flagged = False
        if len(usable) >= BASELINE_COUNT:
            baseline = median_of_three(
                [weeks[p - 1][0] for p in usable[-BASELINE_COUNT:]]
            )
            flagged = baseline > 0 and units > OUTLIER_MULTIPLE * baseline
        status[position] = UNUSUAL if flagged else NORMAL
        if (
            flagged
            and len(order) >= 2
            and all(status[p] == UNUSUAL for p in order[-2:])
        ):
            for p in (*order[-2:], position):
                status[p] = SHIFT
        order.append(position)
    return (
        tuple(order),
        tuple(p for p in order if status[p] == UNUSUAL),
        tuple(p for p in order if status[p] == SHIFT),
    )


def round_6(value):
    """R-9: a fraction rounded to 6 decimals, half away from zero."""
    scaled = value * 10**DECIMALS
    magnitude = math.floor(abs(scaled) + Fraction(1, 2))
    return Fraction(magnitude if scaled >= 0 else -magnitude, 10**DECIMALS)


def check_product(
    weeks,
    stock_on_hand,
    method,
    window,
    smoothing_factor,
    unusual_included,
    scenario_percentage=10,
    safety_margin=10,
):
    """Return the Outcome for a series of (units, stockout) pairs and the settings of FR-20.

    `smoothing_factor` is read as the decimal text of its value, so 0.1 is exactly one tenth.
    """
    valid, unusual, level_shift = classify(weeks)
    # R-2: the valid weeks, minus the unusual weeks when the setting leaves them out.
    calculation = tuple(p for p in valid if unusual_included or p not in unusual)
    sales = [weeks[p - 1][0] for p in calculation]
    needed = window if method == MOVING_AVERAGE else 1

    levels = []
    base = None
    # R-6: at least 3 valid weeks, and enough calculation weeks.
    if len(valid) >= MINIMUM_VALID and len(sales) >= needed:
        if method == MOVING_AVERAGE:
            # R-3: the sum of the last N calculation weeks divided by N.
            base = Fraction(sum(sales[-window:]), window)
        else:
            # R-4: the first level is the first week's sales, then alpha * sales + (1 - alpha) * level.
            alpha = Fraction(str(smoothing_factor))
            levels.append(Fraction(sales[0]))
            for units in sales[1:]:
                levels.append(alpha * units + (1 - alpha) * levels[-1])
            base = levels[-1]

    if base is None:
        return Outcome(
            valid, unusual, level_shift, calculation, (), None, None, None, None, None
        )
    share = Fraction(scenario_percentage, 100)
    margin = Fraction(safety_margin, 100)
    unrounded = base * (1 + margin) - stock_on_hand
    # R-8 and R-9: 6 decimals first, then up to a whole unit, and never below 0.
    quantity = max(0, math.ceil(round_6(unrounded)))
    return Outcome(
        valid,
        unusual,
        level_shift,
        calculation,
        tuple(levels),
        base,
        base * (1 + share),
        max(Fraction(0), base * (1 - share)),
        unrounded,
        quantity,
    )


def _same(found, recorded):
    if found is None or recorded is None:
        return found is None and recorded is None
    return abs(float(found) - recorded) < TOLERANCE


def compare_case(case):
    """Return the differences between this control and a typed row of the `cases` sheet.

    Only the values that the control calculates are compared, and a case with seasonal adjustment on is
    left out, because R-14 is not part of the control. Returns an empty list when everything agrees.
    """
    if case["seasonal_adjustment"] == "on":
        return []
    weeks = [(week.units_sold, week.stockout) for week in case["sales"]]
    outcome = check_product(
        weeks,
        case["stock_on_hand"],
        case["method"],
        case["window"],
        case["smoothing_factor"],
        case["unusual_weeks_setting"] == "included",
        case["scenario_percentage"],
        case["safety_margin"],
    )
    differences = []

    def expect(column, found, same):
        if column in case and not same(found, case[column]):
            differences.append((case["case"], column, found, case[column]))

    expect("valid_weeks", len(outcome.valid), lambda a, b: a == b)
    expect("calculation_weeks", len(outcome.calculation), lambda a, b: a == b)
    expect("unusual_weeks", list(outcome.unusual), lambda a, b: a == b)
    expect("level_shift_weeks", list(outcome.level_shift), lambda a, b: a == b)
    expect(
        "levels",
        outcome.levels,
        lambda a, b: (
            len(a) == len(b) and all(_same(x, y) for x, y in zip(a, b, strict=True))
        ),
    )
    expect("base_forecast", outcome.base, _same)
    expect("normal", outcome.base, _same)
    expect("optimistic", outcome.optimistic, _same)
    expect("pessimistic", outcome.pessimistic, _same)
    expect("order_unrounded", outcome.order_unrounded, _same)
    expect("suggested_order_quantity", outcome.order_quantity, lambda a, b: a == b)
    return differences


def main():
    import answer_key_reader as reader

    cases = reader.cases()
    differences = [d for case in cases for d in compare_case(case)]
    compared = sum(case["seasonal_adjustment"] == "off" for case in cases)
    for difference in differences:
        print("difference:", *difference)
    print(f"{compared} cases compared with the control, {len(differences)} differences")
    return 1 if differences else 0


if __name__ == "__main__":
    sys.exit(main())
