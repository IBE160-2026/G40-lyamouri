"""The geometry of the chart «Hva skjer med salget?» (Story 2.10).

FR-15, FR-16, FR-17, FR-25, NFR-6, NFR-7, AD-3, AD-11, UX-DR5, UX-DR26. The weeks that carry
a marker are read from the reference spreadsheet for every example that states them, so no
expected value is copied into the tests (AD-17); the positions are checked against the
scale that the chart itself draws. The tests use no database.
"""

import ast
import dataclasses
import re
from itertools import pairwise
from pathlib import Path

import answer_key_reader as reader
import pytest

from explanation import chart as texts
from explanation import worksheet
from forecasting import forecast as core
from forecasting.settings import ForecastSettings
from forecasting.trust import RECENT_WEEKS
from forecasting.weeks import Week
from web import chart

LATEST = (2026, 45)
CASES = {row["case"]: row for row in reader.cases()}
SRC = Path(__file__).resolve().parents[1] / "src"


def result_of_case(case, **changes):
    row = CASES[case]
    settings = ForecastSettings(
        method=row["method"],
        window=row["window"],
        smoothing_factor=row["smoothing_factor"],
        unusual_weeks_included=row["unusual_weeks_setting"] == "included",
        scenario_percentage=row["scenario_percentage"],
        safety_margin=row["safety_margin"],
    )
    return core.forecast_product(
        [Week(w.units_sold, w.stockout) for w in row["sales"]],
        row["stock_on_hand"],
        dataclasses.replace(settings, **changes),
    )


def result_of_units(units, stockouts=(), stock_on_hand=0, **changes):
    weeks = [Week(sold, number in stockouts) for number, sold in enumerate(units, 1)]
    return core.forecast_product(
        weeks, stock_on_hand, dataclasses.replace(ForecastSettings(), **changes)
    )


def geometry_of(result, latest=LATEST):
    written = texts.chart_texts(result, "Produkt", *latest)
    return chart.chart_geometry(result, written.axis_history, written.axis_forecast)


# A history that has a stockout run, an unusual week and a level shift: 40 weeks of
# about 10 units, a stockout run at 31 and 32, an unusual week at 34 and a level shift at 37 to 39.
EVERY_MARKER = [10, 11, 9, 10] * 7 + [10, 12, 0, 0, 10, 40, 10, 11, 30, 31, 32, 12]
EVERY_MARKER_STOCKOUTS = (31, 32)


def every_marker_result(**changes):
    return result_of_units(EVERY_MARKER, EVERY_MARKER_STOCKOUTS, **changes)


def y_of(geometry, units):
    """The y of a value on the scale that the chart draws, read from its own ticks."""
    zero, top = geometry.ticks[0], geometry.ticks[-1]
    return zero.y - units * (zero.y - top.y) / int(top.text)


def test_the_marker_series_has_every_kind_of_marked_week():
    """FR-15 to FR-17 (the series of the tests): a stockout run, an unusual week and a level shift,
    so that every marker type is drawn."""
    result = every_marker_result()

    assert result.stockout_weeks == EVERY_MARKER_STOCKOUTS
    assert result.unusual_weeks and result.level_shift_weeks
    assert not set(result.unusual_weeks) & set(result.level_shift_weeks)


# The weeks: FR-25, UX-DR26.


def test_a_history_without_sales_has_no_chart():
    """FR-8, UX-DR10: a product without a sales week has no chart."""
    result = result_of_units([])

    assert chart.chart_geometry(result, (), ()) is None


@pytest.mark.parametrize("length", [1, 2, 8, 12, 13, 49, 50, 104])
def test_the_weeks_are_in_order_at_least_12_apart_and_inside_the_view(length):
    """FR-25, UX-DR26: one dot or marker per week, oldest first, never closer than 12 px,
    and nothing outside the drawn area."""
    result = result_of_units([10 + number % 3 for number in range(length)])
    geometry = geometry_of(result)

    xs = [point.x for line in geometry.lines for point in line]
    assert xs == sorted(xs) and len(set(xs)) == length
    assert all(b - a >= 12 for a, b in pairwise(xs))
    assert geometry.width >= chart.MIN_WIDTH
    points = [p for line in geometry.lines for p in line]
    assert all(
        0 <= p.x <= geometry.width and 0 <= p.y <= geometry.height for p in points
    )


def test_the_chart_has_the_width_it_needs():
    """NFR-6, UX-DR26: the minimum width for a short history, and 12 px per week for 104."""
    short = geometry_of(result_of_units([10, 12, 11, 13, 12, 14, 13, 12]))
    long = geometry_of(result_of_units([10 + n % 3 for n in range(104)]))

    assert short.width == pytest.approx(chart.MIN_WIDTH)
    # The last week sits 103 steps after the first, and the forecast area follows it.
    first = long.lines[0][0].x
    last = long.lines[0][-1].x
    assert last - first == 103 * 12
    assert long.width == last + 3 * chart.FORECAST_STEP + chart.AREA_RIGHT


def test_the_value_axis_has_its_right_edge_place_inside_the_picture():
    """FR-25, NFR-11 (the user's choice A, Story 2.10): the ticks are repeated at the right
    edge, where `right_tick_x` ends 4 units from the width, for a chart with and without a
    forecast and for a short and a long history."""
    for units, stockouts in (
        ([10, 12, 11, 13, 12, 14, 13, 12], ()),
        ([10 + n % 3 for n in range(104)], ()),
        ([10] * 104, tuple(range(1, 103))),
    ):
        geometry = geometry_of(result_of_units(units, stockouts))

        assert geometry.right_tick_x == geometry.width - chart.RIGHT_TICK_GAP
        assert geometry.right_tick_x > max(p.x for line in geometry.lines for p in line)


def tick_boxes_at_the_right_edge(geometry):
    """The boxes of the labels at the right edge: CHAR_WIDTH per digit wide, ending at
    `right_tick_x`, from 10 above to 2 below their baseline, which is 4 below the gridline."""
    boxes = []
    for tick in geometry.ticks:
        width = chart.CHAR_WIDTH * len(tick.text)
        top = tick.y + 4 - 10
        boxes.append(
            (geometry.right_tick_x - width, top, geometry.right_tick_x, top + 12)
        )
    return boxes


def dot_box(point):
    return (
        point.x - chart.DOT_RADIUS,
        point.y - chart.DOT_RADIUS,
        point.x + chart.DOT_RADIUS,
        point.y + chart.DOT_RADIUS,
    )


def test_a_three_digit_value_at_the_right_edge_never_covers_the_last_point():
    """FR-25, NFR-11 (Story 2.10, after the second review): with a forecast exactly on a gridline
    of three digits, or a last sales week on one, the labels at the right edge keep clear of
    the last forecast dot and of the last sales dot."""
    # Eight weeks of 100 units give a forecast of 100, which lies on the gridline 100.
    with_forecast = geometry_of(result_of_units([100] * 8))
    # The last two weeks are the only valid ones, so there is no forecast, and the last
    # sales dot lies on the gridline 100 as well.
    without_forecast = geometry_of(
        result_of_units([100] * 104, stockouts=tuple(range(1, 103)))
    )

    last = with_forecast.forecast.line[-1]
    assert last.y == pytest.approx(
        next(t.y for t in with_forecast.ticks if t.text == "100")
    )
    assert [t.text for t in with_forecast.ticks][-1] == "150"
    assert not [
        box
        for box in tick_boxes_at_the_right_edge(with_forecast)
        if overlaps(box, dot_box(last))
    ]
    assert without_forecast.forecast is None
    last = without_forecast.lines[-1][-1]
    assert last.y == pytest.approx(
        next(t.y for t in without_forecast.ticks if t.text == "100")
    )
    assert not [
        box
        for box in tick_boxes_at_the_right_edge(without_forecast)
        if overlaps(box, dot_box(last))
    ]


def test_the_labels_at_the_right_edge_keep_a_clear_gap_from_the_last_forecast_dot():
    """FR-25, NFR-11, UX-DR26 (finish review of Story 4.2, finding 2): the label of the
    gridline that the last forecast dot lies on stood 1,5 px from the dot; for labels of two,
    three and four digits the gap is at least TICK_CLEARANCE, 8 px."""
    for units in (10, 100, 1000):
        geometry = geometry_of(result_of_units([units] * 8))
        last = geometry.forecast.line[-1]
        dot_right = last.x + chart.DOT_RADIUS
        for left, _, _, _ in tick_boxes_at_the_right_edge(geometry):
            assert left - dot_right >= chart.TICK_CLEARANCE - 1e-9, units


def test_the_right_margin_grows_only_for_labels_of_three_digits_or_more():
    """FR-25, UX-DR26: nothing else in the chart changes. A chart with two-digit labels keeps
    the margin AREA_RIGHT, and a chart with three or four digits widens only the right margin, so
    the weeks stand where they stood and the area ends at the width."""
    two = geometry_of(result_of_units([10 + n % 3 for n in range(104)]))
    three = geometry_of(result_of_units([100 + n % 3 for n in range(104)]))
    four = geometry_of(result_of_units([1000 + n % 3 for n in range(104)]))

    def margin(geometry):
        return geometry.forecast.area_right - geometry.forecast.line[-1].x

    assert [margin(two), margin(three), margin(four)] == [
        chart.AREA_RIGHT,
        chart.DOT_RADIUS
        + chart.TICK_CLEARANCE
        + 3 * chart.CHAR_WIDTH
        + chart.RIGHT_TICK_GAP,
        chart.DOT_RADIUS
        + chart.TICK_CLEARANCE
        + 4 * chart.CHAR_WIDTH
        + chart.RIGHT_TICK_GAP,
    ]
    for geometry in (two, three, four):
        assert geometry.forecast.area_right == geometry.width
        assert geometry.lines[0][0].x == chart.FIRST_X
        assert geometry.lines[0][-1].x == two.lines[0][-1].x


def test_the_values_are_drawn_on_the_scale_of_the_ticks():
    """FR-25: a week's height is its units on the axis that the chart labels."""
    result = result_of_case("E1")
    geometry = geometry_of(result)

    points = [p for line in geometry.lines for p in line]
    for point, units in zip(points, result.sales, strict=True):
        assert point.y == pytest.approx(y_of(geometry, units))
    assert geometry.ticks[0].y == geometry.baseline


@pytest.mark.parametrize(
    "maximum, expected",
    [
        (0, ["0", "1", "2", "3", "4"]),
        (4, ["0", "1", "2", "3", "4"]),
        (17.4, ["0", "5", "10", "15", "20"]),
        (31, ["0", "10", "20", "30", "40"]),
        (520, ["0", "200", "400", "600"]),
    ],
)
def test_the_axis_has_round_gridlines_and_reaches_the_largest_value(maximum, expected):
    """FR-25, UX-DR26: the gridlines are 1, 2 or 5 times a power of ten, and the top of the axis
    is at or above the largest value."""
    interval, intervals = chart._scale(maximum)

    assert [str(interval * step) for step in range(intervals + 1)] == expected
    assert interval * intervals >= maximum


def test_a_scale_has_at_most_four_intervals_and_covers_any_maximum():
    """FR-25, UX-DR26: whatever the largest value, the axis has at most four intervals and
    reaches that value."""
    for maximum in [n / 7 for n in range(0, 20000, 37)]:
        interval, intervals = chart._scale(maximum)
        assert intervals <= 4
        assert interval * intervals >= maximum


# The markers: FR-15 to FR-17, NFR-7, UX-DR5.


def kinds_of(geometry):
    return {
        kind: [m for m in geometry.markers if m.kind == kind]
        for kind in (
            worksheet.OUT,
            worksheet.UNUSUAL,
            worksheet.UNUSUAL_OUT,
            worksheet.SHIFT,
        )
    }


@pytest.mark.parametrize("case", ["E16 (included)", "E19 (included)", "E15 (included)"])
def test_every_flagged_week_of_the_spreadsheet_has_one_marker_of_its_kind(case):
    """FR-15 to FR-17 (E15, E16, E19): a stockout week, an unusual week and a level-shift
    week each get one marker of their own kind, and no week gets two."""
    row = CASES[case]
    geometry = geometry_of(result_of_case(case))
    stockouts = [n for n, w in enumerate(row["sales"], 1) if w.stockout]
    unusual = list(row.get("unusual_weeks") or ())
    shifts = list(row.get("level_shift_weeks") or ())

    by_kind = kinds_of(geometry)
    assert len(by_kind[worksheet.OUT]) == len(stockouts)
    assert len(by_kind[worksheet.UNUSUAL]) == len(unusual)
    assert len(by_kind[worksheet.SHIFT]) == len(shifts)
    assert not by_kind[worksheet.UNUSUAL_OUT]
    points = [m.point for m in geometry.markers]
    assert len(set(points)) == len(points)
    assert len(geometry.markers) + len(geometry.dots) == len(row["sales"])


def test_an_unusual_week_that_is_left_out_is_a_hollow_marker_with_its_units():
    """FR-16, NFR-7 (E8): the setting «holdes utenfor» gives the hollow triangle, which
    differs from the solid one by its drawing; the units stand beside either."""
    included = kinds_of(geometry_of(result_of_case("E8 (included)")))
    left_out = kinds_of(geometry_of(result_of_case("E8 (excluded)")))

    assert len(included[worksheet.UNUSUAL]) == 2 and not included[worksheet.UNUSUAL_OUT]
    assert len(left_out[worksheet.UNUSUAL_OUT]) == 2 and not left_out[worksheet.UNUSUAL]
    units = [str(w.units_sold) for w in CASES["E8 (included)"]["sales"]]
    labels = [m.label for m in left_out[worksheet.UNUSUAL_OUT]]
    assert labels == [units[3], units[4]]


# Two neighbouring unusual weeks at 12 px between the weeks (100 weeks of 10 units, then 40
# and 45), and the same pair with a stockout week before them.
CLOSE_PAIR = [10] * 100 + [40, 45] + [10, 10]
FLANKED_PAIR = [10] * 58 + [0, 40, 45] + [10] * 40


def overlaps(a, b):
    return a[0] < b[2] and b[0] < a[2] and a[1] < b[3] and b[1] < a[3]


def test_every_unusual_week_keeps_its_units_on_a_side_that_is_free():
    """FR-16, NFR-7 (the epic: «an amber triangle with its sales value»): the units of every
    unusual week stay visible at 12 px between the weeks, beside or above the triangle, and
    cover no other marker and no other units."""
    close = geometry_of(result_of_units(CLOSE_PAIR))
    flanked = geometry_of(result_of_units(FLANKED_PAIR, stockouts=(59,)))

    def unusual(geometry):
        return [m for m in geometry.markers if m.kind == worksheet.UNUSUAL]

    assert [m.label for m in unusual(close)] == ["40", "45"]
    assert [m.label for m in unusual(flanked)] == ["40", "45"]
    for geometry in (close, flanked):
        for marker in unusual(geometry):
            box = chart.label_box(marker.point, marker.place, marker.label)
            assert chart.PLOT_LEFT <= box[0] and box[2] <= geometry.width
            assert box[1] >= chart.HEADER_BOTTOM
            others = [m for m in geometry.markers if m is not marker]
            assert not [
                m for m in others if overlaps(box, chart.marker_box(m.kind, m.point))
            ]
            # Nor do the units of two neighbours cover one another.
            boxes = [
                chart.label_box(m.point, m.place, m.label) for m in unusual(geometry)
            ]
            assert not overlaps(boxes[0], boxes[1])


def test_the_units_move_to_a_free_side_when_a_stockout_square_stands_beside_the_triangle():
    """FR-15, FR-16: a stockout week is drawn at its recorded units, so a square can stand
    at the height of the units to the right of an unusual week's triangle. The units then
    stand to the left, and above-left when squares stand on both sides."""
    right_blocked = geometry_of(
        result_of_units([10] * 100 + [40, 40] + [10, 10], stockouts=(102,))
    )
    both_blocked = geometry_of(
        result_of_units([10] * 100 + [40, 40, 40] + [10, 10], stockouts=(101, 103))
    )

    def unusual(geometry):
        return [m for m in geometry.markers if m.kind == worksheet.UNUSUAL]

    assert [(m.label, m.place) for m in unusual(right_blocked)] == [("40", chart.LEFT)]
    assert [(m.label, m.place) for m in unusual(both_blocked)] == [
        ("40", chart.ABOVE_LEFT)
    ]


# Stockout weeks are drawn at their recorded units, so they put squares of a chosen height
# beside an unusual week of 40 units (week 101 of 104, 12 px between the weeks).
def unusual_among_squares(left_two, right_two):
    """The marker of the one unusual week and the geometry, among stockout squares at the
    given units in the weeks 99 and 100 before it and 102 and 103 after it (`None` leaves
    a week without a square)."""
    units = [10] * 100 + [40] + [10] * 3
    stockouts = []
    for offset, value in zip((-2, -1, 1, 2), (*left_two, *right_two), strict=True):
        if value is not None:
            units[100 + offset] = value
            stockouts.append(101 + offset)
    geometry = geometry_of(result_of_units(units, stockouts=tuple(stockouts)))
    (marker,) = [m for m in geometry.markers if m.kind == worksheet.UNUSUAL]
    return marker, geometry


def blocked(marker, geometry, place):
    """Whether the units at `place` would cover another marker."""
    box = chart.label_box(marker.point, place, marker.label)
    others = [m for m in geometry.markers if m is not marker]
    return any(overlaps(box, chart.marker_box(m.kind, m.point)) for m in others)


def test_the_units_stand_above_right_when_the_three_places_before_it_are_blocked():
    """FR-16, NFR-7 (Story 2.10, VG2-2): squares of the stockout weeks before and after
    the triangle block the right side, the left side and above-left, so the units take
    ABOVE_RIGHT, the first free place after them."""
    marker, geometry = unusual_among_squares((40, 50), (None, 40))

    assert marker.place == chart.ABOVE_RIGHT
    for place in (chart.RIGHT, chart.LEFT, chart.ABOVE_LEFT):
        assert blocked(marker, geometry, place)
    assert not blocked(marker, geometry, chart.ABOVE_RIGHT)


def test_the_units_fall_back_to_above_when_no_place_is_free():
    """FR-16, NFR-7 (Story 2.10, VG2-2): when squares block all four places beside and
    above-sideways, the units stand centred above the triangle, where VALUE_TOP leaves
    room for them; that fallback covers the squares only where no side is free."""
    marker, geometry = unusual_among_squares((40, 50), (50, 40))

    assert marker.place == chart.ABOVE
    assert chart.LABEL_PLACES[-1] == chart.ABOVE  # the fallback is the last place
    for place in chart.LABEL_PLACES[:-1]:
        assert blocked(marker, geometry, place)
    box = chart.label_box(marker.point, marker.place, marker.label)
    assert box[1] >= chart.HEADER_BOTTOM  # still below the labels of the header (NFR-7)


def test_the_marker_drawings_of_the_template_match_marker_rise_and_the_collision_boxes():
    """FR-16, FR-17, NFR-7 (Story 2.10, BH2-4): the paths, `r` and the label of the recent
    period in `_chart.html` are the same numbers as `MARKER_RISE`, `marker_box`, the dot
    radius and `RECENT_WEEKS`; a change of one without the other fails here, so the
    drawing and the box in which the units look for a free place never part."""
    template = (SRC / "web" / "templates" / "web" / "_chart.html").read_text(
        encoding="utf-8"
    )
    origin = chart.Point(0, 0)

    triangle = re.search(r'd="M0 -(\d+) (\d+) (\d+)H-(\d+)z"', template)
    assert triangle, "the triangle path of _chart.html was not found"
    rise, right, fall, left = (int(n) for n in triangle.groups())
    assert (-left, -rise, right, fall) == chart.marker_box(worksheet.UNUSUAL, origin)
    assert rise == chart.MARKER_RISE
    assert chart.marker_box(worksheet.UNUSUAL_OUT, origin) == chart.marker_box(
        worksheet.UNUSUAL, origin
    )

    square = re.search(
        r'class="m-out" x="(-\d+)" y="(-\d+)" width="(\d+)" height="(\d+)"', template
    )
    assert square, "the stockout square of _chart.html was not found"
    x, y, width, height = (int(n) for n in square.groups())
    assert (x, y, x + width, y + height) == chart.marker_box(worksheet.OUT, origin)

    diamond = re.search(r'd="M0 -(\d+) (\d+) 0 0 (\d+)-(\d+) 0z"', template)
    assert diamond, "the level-shift diamond of _chart.html was not found"
    top, right, bottom, left = (int(n) for n in diamond.groups())
    assert (-left, -top, right, bottom) == chart.marker_box(worksheet.SHIFT, origin)

    # The units stand at the offsets of their place, which rise by MARKER_RISE + 4.
    assert 'x="{{ marker.place.dx|coord }}" y="{{ marker.place.dy|coord }}"' in template
    assert chart.ABOVE.dy == -(chart.MARKER_RISE + 4)
    # The dots and the label of the recent period use the module's numbers too.
    radii = set(re.findall(r'class="c-(?:f?dot)" [^>]*r="([\d.]+)"', template))
    assert radii, "no dot radius was found in _chart.html"
    assert radii == {str(chart.DOT_RADIUS)}
    assert f"Siste {RECENT_WEEKS} uker" in template


def test_the_units_stand_to_the_right_when_the_weeks_are_spread():
    """FR-16 (E8): at the spread of a short history the neighbouring weeks are far enough
    away, so both units stand to the right of their triangles."""
    short = geometry_of(result_of_case("E8 (included)"))
    unusual = [m for m in short.markers if m.kind == worksheet.UNUSUAL]

    assert [(m.label, m.place) for m in unusual] == [
        (str(CASES["E8 (included)"]["sales"][n].units_sold), chart.RIGHT)
        for n in (3, 4)
    ]


def test_a_week_with_a_marker_has_no_dot_and_the_others_have():
    """FR-15 to FR-17, NFR-7: a week with a marker has no dot, every other week has one, and
    all three marker types are drawn."""
    result = every_marker_result()
    geometry = geometry_of(result)

    marked = {m.point for m in geometry.markers}
    assert not marked & set(geometry.dots)
    assert len(geometry.markers) + len(geometry.dots) == len(EVERY_MARKER)
    assert {m.kind for m in geometry.markers} == {
        worksheet.OUT,
        worksheet.UNUSUAL,
        worksheet.SHIFT,
    }


def test_a_stockout_week_breaks_the_line_and_a_dashed_connector_bridges_the_run():
    """FR-15: the line stops before a run of stockout weeks and starts after it, and one
    connector runs from the week before to the week after (E16: weeks 4 and 5, and 7)."""
    row = CASES["E16 (included)"]
    geometry = geometry_of(result_of_case("E16 (included)"))

    assert [len(line) for line in geometry.lines] == [3, 1, 2]
    first, second = geometry.connectors
    # The run 4 and 5 is bridged from week 3 to week 6, and week 7 from week 6 to week 8.
    assert first == (geometry.lines[0][-1], geometry.lines[1][0])
    assert second == (geometry.lines[1][-1], geometry.lines[2][0])
    assert len(geometry.markers) == 6 and len(row["sales"]) == 9


def test_a_stockout_at_either_end_has_a_marker_and_no_connector():
    """FR-15: nothing bridges a run that has no week on one side."""
    result = result_of_units([0, 0, 10, 11, 10, 12, 10, 11, 0], stockouts=(1, 2, 9))
    geometry = geometry_of(result)

    assert geometry.connectors == ()
    assert [len(line) for line in geometry.lines] == [6]
    assert len([m for m in geometry.markers if m.kind == worksheet.OUT]) == 3


# The forecast: FR-10, FR-25.


def test_the_forecast_region_follows_the_last_week_with_the_scenario_band():
    """FR-10, FR-25 (E1, E3): three weeks on a line at the week forecasts, joined to the
    last sales week, and a band from the pessimistic to the optimistic value."""
    result = result_of_case("E1")
    geometry = geometry_of(result)
    region = geometry.forecast
    last = geometry.lines[-1][-1]

    assert region.connector == (last, region.line[0])
    assert [p.x for p in region.line] == [
        last.x + chart.FORECAST_STEP * n for n in (1, 2, 3)
    ]
    for point, value in zip(region.line, result.week_forecasts, strict=True):
        assert point.y == pytest.approx(y_of(geometry, value))
    for upper, lower, scenario in zip(
        region.upper_edge, region.lower_edge, result.scenarios, strict=True
    ):
        assert upper.y == pytest.approx(y_of(geometry, scenario.optimistic))
        assert lower.y == pytest.approx(y_of(geometry, scenario.pessimistic))
        assert upper.y < lower.y
    assert region.band == region.upper_edge + tuple(reversed(region.lower_edge))
    assert region.area_left == last.x + chart.AREA_GAP
    assert region.area_right == region.line[-1].x + chart.AREA_RIGHT


def test_the_chart_draws_the_values_of_the_spreadsheet():
    """FR-10 (E3): the optimistic, normal and pessimistic value of the example stand at
    their heights on the axis."""
    row = CASES["E3"]
    geometry = geometry_of(result_of_case("E3"))
    region = geometry.forecast

    # The spreadsheet states its values to three decimals, so the heights agree to 0.05 px.
    for edge, name in (
        (region.upper_edge[0], "optimistic"),
        (region.line[0], "normal"),
        (region.lower_edge[0], "pessimistic"),
    ):
        assert edge.y == pytest.approx(y_of(geometry, row[name]), abs=0.05)


def test_a_product_without_a_forecast_has_no_forecast_region():
    """UX-DR10 (E11 a): the weeks that exist and nothing more."""
    geometry = geometry_of(result_of_case("E11 a"))

    assert geometry.forecast is None
    assert geometry.lines and geometry.markers


def test_the_scale_reaches_the_optimistic_value():
    """FR-10, FR-25: The top of the axis covers the largest of the sales and the scenarios."""
    result = result_of_units([10, 10, 10, 10, 10, 10], scenario_percentage=50)
    geometry = geometry_of(result)

    assert int(geometry.ticks[-1].text) >= result.scenarios[0].optimistic
    assert geometry.forecast.upper_edge[0].y >= geometry.ticks[-1].y


def test_the_captions_stand_below_the_band_or_above_it_when_the_band_is_low():
    """FR-10, UX-DR26: The three captions never sit on the band: at the bottom of the area normally, at
    the top when the forecast lies near the baseline."""
    high = geometry_of(result_of_case("E1")).forecast
    low = geometry_of(result_of_units([20, 1, 1, 1, 1, 1, 1, 1, 1, 1])).forecast

    assert high.caption_y == chart.CAPTIONS_BOTTOM
    assert low.caption_y == chart.CAPTIONS_TOP


def test_the_captions_keep_clear_of_a_tall_band():
    """FR-10, UX-DR26: A band that reaches into both the lower and the upper rows (a scenario percentage of
    50) leaves the captions on the lower rows, and a low or a middle band leaves a clear
    set of rows to them."""
    tall = geometry_of(result_of_units([10] * 8, scenario_percentage=50)).forecast
    middle = geometry_of(result_of_case("E1")).forecast

    assert tall.caption_y == chart.CAPTIONS_BOTTOM
    assert middle.caption_y == chart.CAPTIONS_BOTTOM
    for region in (tall, middle):
        rows = region.caption_y
        block = (rows[0] - chart.CAPTION_ASCENT, rows[-1] + chart.CAPTION_DESCENT)
        top = min(p.y for p in region.upper_edge)
        bottom = max(p.y for p in region.lower_edge)
        if region is middle:
            assert (
                bottom + chart.CAPTION_MARGIN <= block[0]
                or block[1] + chart.CAPTION_MARGIN <= top
            )


def test_all_zero_sales_have_a_scale_and_a_band_on_the_baseline():
    """E23: the scale still runs 0 to 4, and the forecast and the band lie on the baseline."""
    geometry = geometry_of(result_of_case("E23"))
    region = geometry.forecast

    assert [t.text for t in geometry.ticks] == ["0", "1", "2", "3", "4"]
    assert {p.y for p in region.line} == {geometry.baseline}
    assert region.upper_edge == region.lower_edge


# The recent period and the axis: UX-DR26.


@pytest.mark.parametrize(
    "length, line", [(5, False), (12, False), (13, True), (104, True)]
)
def test_the_recent_period_has_a_line_only_when_the_history_is_longer(length, line):
    """UX-DR26: «Siste 12 uker» is marked half a step before the oldest of the last 12
    weeks, and not at all when the whole history lies in them."""
    result = result_of_units([10 + n % 3 for n in range(length)])
    geometry = geometry_of(result)
    xs = [p.x for run in geometry.lines for p in run]

    if not line:
        assert geometry.recent_x is None
        return
    assert xs[-13] < geometry.recent_x < xs[-12]
    assert geometry.recent_x == pytest.approx((xs[-13] + xs[-12]) / 2)


def test_the_axis_names_the_new_year_and_no_two_labels_touch():
    """UX-DR26: the first week of a year reads «1/2026», and the labels, by their widths,
    never overlap one another."""
    geometry = geometry_of(result_of_units([10 + n % 3 for n in range(104)]))
    labels = geometry.axis_labels

    assert [label.text for label in labels if label.year] == ["1/2025", "1/2026"]
    assert labels[-1].text == "45"
    for a, b in pairwise(labels):
        need = chart.CHAR_WIDTH * (len(a.text) + len(b.text)) / 2 + chart.LABEL_GAP
        assert b.x - a.x >= need, (a.text, b.text)


def test_every_week_of_a_short_history_has_its_label_and_the_forecast_weeks_follow():
    """FR-25, UX-DR26 (E1): every week of a short history has its label and the forecast weeks follow."""
    geometry = geometry_of(result_of_case("E1"))

    assert [label.text for label in geometry.axis_labels] == [
        "38",
        "39",
        "40",
        "41",
        "42",
        "43",
        "44",
        "45",
    ]
    assert [label.text for label in geometry.forecast.axis_labels] == ["46", "47", "48"]


def test_the_forecast_weeks_cross_the_new_year_on_the_axis():
    """UX-DR26: week 53 of 2026 and then «1/2027»."""
    geometry = geometry_of(result_of_case("E1"), latest=(2026, 52))

    assert [label.text for label in geometry.forecast.axis_labels] == [
        "53",
        "1/2027",
        "2",
    ]


# The code: AD-1, AD-3, AD-11.


def test_a_position_is_written_with_a_decimal_point():
    """AD-3: the template writes a position with `coordinate`, never as a Django float
    that the Norwegian locale would write with a comma."""
    assert chart.coordinate(12.5) == "12.5"
    assert chart.coordinate(250) == "250.0"
    assert "," not in chart.coordinate(1234.56)


def test_the_geometry_module_imports_only_the_standard_library_and_the_core():
    """AD-11: `web/chart.py` is a pure function of the result: no Django, no database."""
    tree = ast.parse((SRC / "web" / "chart.py").read_text(encoding="utf-8"))
    imported = {
        (node.module or "").partition(".")[0]
        for node in ast.walk(tree)
        if isinstance(node, ast.ImportFrom)
    } | {
        alias.name.partition(".")[0]
        for node in ast.walk(tree)
        if isinstance(node, ast.Import)
        for alias in node.names
    }

    assert imported <= {"dataclasses", "typing", "explanation", "forecasting"}
