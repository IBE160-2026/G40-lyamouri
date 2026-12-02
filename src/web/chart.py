"""The geometry of the chart «Hva skjer med salget?» (AD-11; FR-15 to FR-17, FR-25, NFR-6, NFR-7, UX-DR26).

A pure function that turns a `ProductResult` and the week labels of `explanation/chart.py`
into positions in the SVG's own units, which the browser draws at least 1:1 in CSS pixels
(a panel wider than the chart scales it up), so the 12 and 13 px labels never shrink. It reads no Django setting, clock, file or database
(the company's setting for unusual weeks reaches it through `result.settings`), imports nothing
from Django and computes no forecast: every value comes from the result.
`coordinate` is the one place that writes a position as an attribute value, with a decimal
point, because Django would write a float with the decimal comma of the Norwegian locale.
"""

from dataclasses import dataclass
from typing import NamedTuple

from explanation.worksheet import OUT, SHIFT, UNUSUAL, UNUSUAL_OUT
from forecasting import display
from forecasting.horizon import HORIZON_WEEKS
from forecasting.trust import RECENT_WEEKS

HEIGHT = 290
BASELINE = 250
# The forecast area and the line of the recent period start here.
AREA_TOP = 24
# The labels of the region and of the recent period end here. The scale reaches VALUE_TOP,
# so the tallest marker (an unusual week's triangle rises MARKER_RISE above its point, and
# the units stand beside it) stays below them.
HEADER_BOTTOM = 44
MARKER_RISE = 12
# The height of the units of an unusual week, which stand above its triangle when both
# neighbouring weeks are marked.
LABEL_HEIGHT = 14
VALUE_TOP = HEADER_BOTTOM + MARKER_RISE + LABEL_HEIGHT + 4
PLOT_LEFT = 56
# The value axis is repeated at the right edge, so the scale stays in view when the frame opens at
# the newest weeks; its labels end this far from the edge.
RIGHT_TICK_GAP = 4
# The labels at the right edge keep at least this far from the last point, a dot of this radius
# (the template draws it with r="4.5"), so a label of three digits or more never covers it. The
# clearance was 1,5 px and the label of two digits stood against the last dot; 8 px (finish review
# of Story 4.2) leaves a clear gap.
DOT_RADIUS = 4.5
TICK_CLEARANCE = 8
FIRST_X = 64
MIN_WIDTH = 840
# FR-25, UX-DR26: the weeks are never closer than this, so the dots of neighbouring weeks stay
# apart. The markers are wider (the triangle is 20 px, the diamond 14 px), so neighbouring
# markers can overlap by up to 8 px at this step. A short history is not spread further than
# MAX_STEP.
MIN_STEP = 12
MAX_STEP = 120
FORECAST_STEP = 58
AREA_GAP = 29
AREA_RIGHT = 32
# The week labels: at least this far apart, and a label is about this wide per character.
LABEL_PITCH = 28
CHAR_WIDTH = 7
LABEL_GAP = 8
# The largest value that a scale is built for when every week sold nothing.
MIN_TOP = 4
# The captions of the scenarios stand in the lower rows of the forecast area, or in the upper
# rows when the band reaches into the lower ones; a caption is about 13 px above and 4 px
# below its baseline and keeps 6 px from the band.
CAPTIONS_BOTTOM = (BASELINE - 48, BASELINE - 30, BASELINE - 12)
CAPTIONS_TOP = (62, 80, 98)
CAPTION_ASCENT = 13
CAPTION_DESCENT = 4
CAPTION_MARGIN = 6
# The units of an unusual week stand this far to the side of its triangle.
VALUE_DX = 16


@dataclass(frozen=True)
class Frame:
    """The fixed places of the chart's texts, so the template holds no position of its own."""

    left: float = PLOT_LEFT
    tick_x: float = 46
    title_x: float = 8
    title_y: float = 18
    week_label_y: float = 276
    recent_label_y: float = 40
    region_label_y: float = 42


class Point(NamedTuple):
    x: float
    y: float


class LabelPlace(NamedTuple):
    """Where the units of an unusual week stand, relative to its point: the offsets and the
    text anchor («start», «end» or «middle»)."""

    dx: float
    dy: float
    anchor: str


RIGHT = LabelPlace(VALUE_DX, 2, "start")
LEFT = LabelPlace(-VALUE_DX, 2, "end")
ABOVE_LEFT = LabelPlace(-2, -(MARKER_RISE + 4), "end")
ABOVE_RIGHT = LabelPlace(2, -(MARKER_RISE + 4), "start")
ABOVE = LabelPlace(0, -(MARKER_RISE + 4), "middle")
# The places in the order that the units try them: beside the triangle first.
LABEL_PLACES = (RIGHT, LEFT, ABOVE_LEFT, ABOVE_RIGHT, ABOVE)


class Marker(NamedTuple):
    """A week with a status marker: its kind (the worksheet's), its place and, for an
    unusual week, its units as text with the place of the text."""

    kind: str
    point: Point
    label: str | None
    place: LabelPlace | None


class AxisLabel(NamedTuple):
    x: float
    text: str
    year: bool


class Tick(NamedTuple):
    y: float
    text: str


@dataclass(frozen=True)
class ForecastGeometry:
    """The forecast region: the area, the line through the three weeks, the connector from
    the last sales week, the band with its edges and the captions' places."""

    area_left: float
    area_right: float
    line: tuple[Point, ...]
    connector: tuple[Point, Point]
    band: tuple[Point, ...]
    upper_edge: tuple[Point, ...]
    lower_edge: tuple[Point, ...]
    caption_x: float
    caption_y: tuple[float, ...]
    axis_labels: tuple[AxisLabel, ...]


@dataclass(frozen=True)
class ChartGeometry:
    """Everything the template draws, in the units of the viewBox. `lines` are the runs
    of weeks that the sales line joins, `connectors` the dashed bridges over stockout
    weeks, `dots` the weeks without a marker."""

    width: float
    height: float
    top: float
    baseline: float
    frame: Frame
    right_tick_x: float
    ticks: tuple[Tick, ...]
    axis_labels: tuple[AxisLabel, ...]
    lines: tuple[tuple[Point, ...], ...]
    connectors: tuple[tuple[Point, Point], ...]
    dots: tuple[Point, ...]
    markers: tuple[Marker, ...]
    recent_x: float | None
    forecast: ForecastGeometry | None

    @property
    def edge_labels_on_area(self):
        """Whether the value labels at the right edge stand on the tint of the forecast area
        (so their halo is the tint) and not on the panel: only with a forecast, and only when
        the area reaches the labels. A short history keeps the minimum width, so the area
        ends before the edge and the labels stand on white. «Enheter per uke» at the right
        edge is above the area and always stands on white."""
        return self.forecast is not None and (
            self.right_tick_x <= self.forecast.area_right
        )


def coordinate(value):
    """A position as an attribute value: «12.5», never «12,5»."""
    return f"{value:.1f}"


def marker_box(kind, point):
    """The box (left, top, right, bottom) that a marker covers: the triangle is 20 wide and
    rises MARKER_RISE and falls 5, the diamond is 14 and the square 12."""
    if kind in (UNUSUAL, UNUSUAL_OUT):
        return point.x - 10, point.y - MARKER_RISE, point.x + 10, point.y + 5
    half = 7 if kind == SHIFT else 6
    return point.x - half, point.y - half, point.x + half, point.y + half


def label_box(point, place, text):
    """The box that the units of an unusual week cover: CHAR_WIDTH per digit wide, from 10
    above to 2 below the baseline."""
    width = CHAR_WIDTH * len(text)
    x = point.x + place.dx
    left = {"start": x, "end": x - width, "middle": x - width / 2}[place.anchor]
    top = point.y + place.dy - 10
    return left, top, left + width, top + 12


def _overlap(a, b):
    return a[0] < b[2] and b[0] < a[2] and a[1] < b[3] and b[1] < a[3]


def _caption_rows(upper, lower):
    """The rows of the three captions: the lower ones, the upper ones when the band reaches
    into the lower rows, and the lower ones when it reaches into both."""
    band_top = min(point.y for point in upper)
    band_bottom = max(point.y for point in lower)

    def free(rows):
        start, end = rows[0] - CAPTION_ASCENT, rows[-1] + CAPTION_DESCENT
        return end + CAPTION_MARGIN <= band_top or band_bottom + CAPTION_MARGIN <= start

    if free(CAPTIONS_BOTTOM) or not free(CAPTIONS_TOP):
        return CAPTIONS_BOTTOM
    return CAPTIONS_TOP


def _step(length):
    if length < 2:
        return MAX_STEP
    room = MIN_WIDTH - (HORIZON_WEEKS * FORECAST_STEP + AREA_RIGHT) - FIRST_X
    return min(MAX_STEP, max(MIN_STEP, room / (length - 1)))


def _scale(maximum):
    """The top of the value axis and its gridlines: 1, 2 or 5 times a power of ten, at most
    four intervals, the top at or above the largest value."""
    maximum = max(maximum, MIN_TOP)
    magnitude = 1
    while True:
        for factor in (1, 2, 5):
            step = factor * magnitude
            intervals = int(-(-maximum // step))
            if intervals <= 4:
                return step, intervals
        magnitude *= 10


def _axis_labels(labels, xs, step):
    """The week labels that fit: every n-th week counted back from the last one, and every
    label that carries a year. A regular label that would touch a year label is dropped."""
    pitch = int(-(-LABEL_PITCH // step))
    years = {i for i, text in enumerate(labels) if "/" in text}

    def half_width(text):
        return CHAR_WIDTH * len(text) / 2

    chosen = set(years)
    for i in range(len(labels) - 1, -1, -pitch):
        if i in years:
            continue
        reach = half_width(labels[i]) + LABEL_GAP
        if all(abs(xs[i] - xs[j]) >= reach + half_width(labels[j]) for j in years):
            chosen.add(i)
    return tuple(AxisLabel(xs[i], labels[i], i in years) for i in sorted(chosen))


def chart_geometry(result, axis_history, axis_forecast):
    """The geometry of a product's chart, or None when it has no sales week.

    `axis_history` holds one axis label per week, oldest first, and `axis_forecast` the
    three labels of the forecast weeks (empty without a forecast), as `explanation/chart.py`
    writes them.
    """
    length = result.history_length
    if not length:
        return None
    step = _step(length)
    xs = [FIRST_X + index * step for index in range(length)]
    last_x = xs[-1]
    forecast = result.base_forecast is not None

    highest = max(result.sales)
    if forecast:
        highest = max(highest, *(scenario.optimistic for scenario in result.scenarios))
    interval, intervals = _scale(highest)
    top = interval * intervals
    unit = (BASELINE - VALUE_TOP) / top

    def y_of(value):
        return BASELINE - value * unit

    ticks = tuple(
        Tick(y_of(value), display.whole_number(value))
        for value in range(0, top + 1, interval)
    )

    points = [Point(x, y_of(units)) for x, units in zip(xs, result.sales, strict=True)]
    # A week has one kind at most: stockout weeks are never classified (R-1), and the weeks
    # of a level shift are not unusual weeks (R-11).
    kinds = {}
    for position in result.stockout_weeks:
        kinds[position] = OUT
    for position in result.unusual_weeks:
        kinds[position] = (
            UNUSUAL if result.settings.unusual_weeks_included else UNUSUAL_OUT
        )
    for position in result.level_shift_weeks:
        kinds[position] = SHIFT

    # The units of an unusual week (FR-16: the triangle has its sales value) stand on the
    # first side where they cover no other marker. When no side is free they stand above the
    # triangle, which VALUE_TOP leaves room for.
    boxes = {
        position: marker_box(kind, points[position - 1])
        for position, kind in kinds.items()
    }

    def units_label(position):
        if kinds[position] not in (UNUSUAL, UNUSUAL_OUT):
            return None, None
        text = display.whole_number(result.sales[position - 1])
        point = points[position - 1]
        others = [box for other, box in boxes.items() if other != position]
        for place in LABEL_PLACES:
            box = label_box(point, place, text)
            if not any(_overlap(box, other) for other in others):
                return text, place
        return text, ABOVE

    markers = tuple(
        Marker(kinds[position], points[position - 1], *units_label(position))
        for position in sorted(kinds)
    )
    # The dots sit on every week without a marker; the step is never below MIN_STEP.
    dots = tuple(
        point for position, point in enumerate(points, start=1) if position not in kinds
    )

    # The sales line breaks at a stockout week, and a dashed connector bridges each run of
    # them, from the week before to the week after (FR-15). A run at either end has none.
    lines, connectors, run, gap_from = [], [], [], None
    for position, point in enumerate(points, start=1):
        if position in result.stockout_weeks:
            if run:
                lines.append(tuple(run))
                gap_from, run = run[-1], []
            continue
        if gap_from is not None:
            connectors.append((gap_from, point))
            gap_from = None
        run.append(point)
    if run:
        lines.append(tuple(run))

    recent_x = None
    if length > RECENT_WEEKS:
        # Half a step before the oldest of the last weeks.
        recent_x = (xs[-RECENT_WEEKS - 1] + xs[-RECENT_WEEKS]) / 2

    region = None
    # The right margin is AREA_RIGHT, and wider only when the labels at the right edge need it: two
    # digits fit in it, three or more would reach the last point. Room for the forecast area only
    # when there is a forecast.
    tick_width = CHAR_WIDTH * max(len(tick.text) for tick in ticks)
    margin = max(AREA_RIGHT, DOT_RADIUS + TICK_CLEARANCE + tick_width + RIGHT_TICK_GAP)
    right = margin + (HORIZON_WEEKS * FORECAST_STEP if forecast else 0)
    width = max(MIN_WIDTH, last_x + right)
    if forecast:
        fx = [last_x + FORECAST_STEP * number for number in range(1, HORIZON_WEEKS + 1)]
        line = tuple(
            Point(x, y_of(value))
            for x, value in zip(fx, result.week_forecasts, strict=True)
        )
        upper = tuple(
            Point(x, y_of(scenario.optimistic))
            for x, scenario in zip(fx, result.scenarios, strict=True)
        )
        lower = tuple(
            Point(x, y_of(scenario.pessimistic))
            for x, scenario in zip(fx, result.scenarios, strict=True)
        )
        region = ForecastGeometry(
            area_left=last_x + AREA_GAP,
            area_right=fx[-1] + margin,
            line=line,
            connector=(points[-1], line[0]),
            band=upper + tuple(reversed(lower)),
            upper_edge=upper,
            lower_edge=lower,
            caption_x=last_x + AREA_GAP + 10,
            caption_y=_caption_rows(upper, lower),
            axis_labels=tuple(
                AxisLabel(x, text, False)
                for x, text in zip(fx, axis_forecast, strict=True)
            ),
        )

    return ChartGeometry(
        width=width,
        height=HEIGHT,
        top=AREA_TOP,
        baseline=BASELINE,
        frame=Frame(),
        right_tick_x=width - RIGHT_TICK_GAP,
        ticks=ticks,
        axis_labels=_axis_labels(axis_history, xs, step),
        lines=tuple(lines),
        connectors=tuple(connectors),
        dots=dots,
        markers=markers,
        recent_x=recent_x,
        forecast=region,
    )
