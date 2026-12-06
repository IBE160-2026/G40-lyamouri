"""The independent control of the rules against the core and the workbook (Improvement 2, G1).

DR-3, AD-17, NFR-2, SM-1. `reference/independent_check.py` is written from the PRD text with the standard
library only and exact fractions. It is checked here in two directions: against the answer key (every
case of the reference spreadsheet, whose values were derived by hand, so no expected value stands in
this file) and against the core on many seeded random series. The two share the group's reading of the
PRD, so the test shows that the code follows the same rules in two independent implementations, not that
the rules are right; the workbook is the check on the rules.
"""

import ast
import random
from decimal import Decimal
from fractions import Fraction
from pathlib import Path

import answer_key_reader as reader
import independent_check as control
import pytest

from forecasting.forecast import forecast_product
from forecasting.settings import ForecastSettings
from forecasting.weeks import Week

SOURCE = Path(control.__file__)
SERIES = 2400
SEED = 20261206
ALPHAS = (Decimal("0.1"), Decimal("0.5"), Decimal("0.9"))
WINDOWS = (2, 3, 12)
# Close enough for a float calculation of a handful of operations on whole numbers.
FLOAT_TOLERANCE = 1e-9


def random_series(rng):
    """A series of 0 to 110 weeks as (units, stockout) pairs, built by one of several patterns so that
    ties, zeros, exact doubles, spikes, level shifts and stockout weeks all occur."""
    length = rng.choice(
        [0, 1, 2, 3, 4, 5, 6, 8, 12, 13, 20, 30, 52, 104, 110, rng.randint(0, 110)]
    )
    pattern = rng.choice(["small", "level", "spikes", "shift", "doubles", "zeros"])
    level = rng.randint(1, 60)
    stockout_chance = rng.choice([0, 0, 0.1, 0.3])
    weeks = []
    units = None
    for position in range(length):
        if pattern == "small":
            units = rng.randint(0, 6)
        elif pattern == "level":
            units = max(0, level + rng.randint(-level // 3 - 1, level // 3 + 1))
        elif pattern == "spikes":
            units = level * rng.choice([1, 1, 1, 1, 2, 3, 5]) + rng.randint(-1, 1)
        elif pattern == "shift":
            units = level * (1 + position * 3 // max(length, 1)) + rng.randint(-1, 1)
        elif pattern == "doubles":
            units = rng.choice([level, level, 2 * level, 2 * level + 1, 4 * level])
        else:
            units = rng.choice([0, 0, 0, level, 2 * level])
        weeks.append((max(0, units), rng.random() < stockout_chance))
    return weeks


def close(found, expected):
    if found is None or expected is None:
        return found is None and expected is None
    return abs(found - float(expected)) <= FLOAT_TOLERANCE * max(
        1.0, abs(float(expected))
    )


def test_the_control_imports_nothing_from_the_application():
    """DR-3, AD-17: the control imports only the standard library, so it cannot share code with the core."""
    imported = set()
    for node in ast.walk(ast.parse(SOURCE.read_text(encoding="utf-8"))):
        if isinstance(node, ast.Import):
            imported |= {alias.name.split(".")[0] for alias in node.names}
        elif isinstance(node, ast.ImportFrom):
            imported.add(node.module.split(".")[0])
    # answer_key_reader is imported inside main() only, to read the workbook.
    assert imported <= {"math", "sys", "fractions", "typing", "answer_key_reader"}
    top_level = [
        n
        for n in ast.parse(SOURCE.read_text(encoding="utf-8")).body
        if isinstance(n, ast.Import | ast.ImportFrom)
    ]
    assert not any(getattr(n, "module", None) == "answer_key_reader" for n in top_level)


@pytest.mark.parametrize(
    "case",
    [c for c in reader.cases() if c["seasonal_adjustment"] == "off"],
    ids=lambda c: c["case"],
)
def test_the_control_gives_the_value_of_every_workbook_case(case):
    """DR-3, AD-17: for every case of the reference spreadsheet without seasonal adjustment, the control
    finds every value it calculates that the case states, the hand-derived HAND cases with the factors
    0.1 and 0.9 and the window 2 included."""
    assert control.compare_case(case) == []


def test_the_control_compares_the_hand_derived_alpha_and_window_cases():
    """DR-3, AD-17, R-3, R-4: the cases of alpha 0.1, alpha 0.9 and window 2 are part of what the control is compared with."""
    cases = [c for c in reader.cases() if c["example"] == "HAND"]
    compared = {c["case"] for c in cases if control.compare_case(c) == []}
    assert {c["case"] for c in cases} == compared
    assert {
        c["smoothing_factor"] for c in cases if c["method"] == "exponential_smoothing"
    } >= {0.1, 0.9}
    assert 2 in {c["window"] for c in cases if c["method"] == "moving_average"}


def test_the_control_values_are_exact_fractions():
    """R-4, R-9: the control calculates with exact fractions: alpha 0.1 is exactly one tenth, and the level after
    two weeks of 10 then 20 is exactly 11."""
    outcome = control.check_product(
        [(10, False), (20, False), (30, False)],
        stock_on_hand=0,
        method="exponential_smoothing",
        window=3,
        smoothing_factor=0.1,
        unusual_included=True,
    )
    assert outcome.levels[1] == Fraction(11)
    assert outcome.levels[2] == Fraction("12.9")


def test_the_core_and_the_control_agree_on_seeded_random_series():
    """NFR-2, DR-3: on 2400 seeded random series, each run with the factors 0.1, 0.5 and 0.9 and the
    windows 2, 3 and 12, with unusual weeks included and excluded, the core and the control find the same
    valid, unusual, level-shift and calculation weeks, the same base forecast, scenarios and order
    quantity, and the same absence of a forecast."""
    rng = random.Random(SEED)
    differences = []
    compared = 0
    seen = {
        "unusual": 0,
        "level_shift": 0,
        "no_forecast": 0,
        "forecast": 0,
        "stockout": 0,
    }
    for _ in range(SERIES):
        series = random_series(rng)
        stock = rng.choice([0, 0, 5, 40, rng.randint(0, 300)])
        scenario, margin = rng.choice([(10, 10), (0, 0), (50, 100), (20, 50)])
        weeks = [Week(units, stockout) for units, stockout in series]
        configurations = [("moving_average", w, Decimal("0.3")) for w in WINDOWS]
        configurations += [("exponential_smoothing", 3, a) for a in ALPHAS]
        for method, window, alpha in configurations:
            for included in (True, False):
                settings = ForecastSettings(
                    method=method,
                    window=window,
                    smoothing_factor=alpha,
                    unusual_weeks_included=included,
                    scenario_percentage=scenario,
                    safety_margin=margin,
                )
                core = forecast_product(weeks, stock, settings)
                found = control.check_product(
                    series, stock, method, window, alpha, included, scenario, margin
                )
                compared += 1
                first = core.scenarios[0] if core.scenarios else None
                same = (
                    core.valid_weeks == found.valid
                    and core.unusual_weeks == found.unusual
                    and core.level_shift_weeks == found.level_shift
                    and core.calculation_weeks == found.calculation
                    and len(core.levels) == len(found.levels)
                    and all(
                        close(a, b)
                        for a, b in zip(core.levels, found.levels, strict=True)
                    )
                    and close(core.base_forecast, found.base)
                    and close(first and first.optimistic, found.optimistic)
                    and close(first and first.pessimistic, found.pessimistic)
                    and close(core.order_unrounded, found.order_unrounded)
                    and core.suggested_order_quantity == found.order_quantity
                )
                if not same:
                    differences.append((series, stock, settings))
                seen["unusual"] += bool(found.unusual)
                seen["level_shift"] += bool(found.level_shift)
                seen["no_forecast"] += found.base is None
                seen["forecast"] += found.base is not None
                seen["stockout"] += any(s for _, s in series)
    assert compared == SERIES * 12
    assert differences == [], differences[:1]
    # The comparison is not empty: every kind of outcome occurs many times.
    assert all(count > 200 for count in seen.values()), seen
