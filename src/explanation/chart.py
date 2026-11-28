"""The wording of the chart «Hva skjer med salget?» (AD-4, NFR-11; FR-15 to FR-17, FR-25, UX-DR26, UX-DR27).

The sentences follow the EXPERIENCE.md Message Catalogue word for word. The status words
and shapes are the worksheet's own, so the chart, the tags and the table of weeks never
disagree. Every number and every week label is written through `forecasting/display.py`
(AD-3), and a week's ISO week comes from the latest data week through
`forecasting/horizon.py`. The texts read the `ProductResult` only. Only the standard
library and `forecasting/` are imported (AD-1).
"""

from typing import NamedTuple

from explanation import worksheet
from explanation.trust import and_list
from forecasting import display
from forecasting.horizon import horizon_weeks

NO_FORECAST = "Ingen prognose for dette produktet."
NO_MARKERS = "Ingen uker er utsolgte, uvanlige eller nytt nivå."
NOTE = "Tallene i diagrammet står i tabellene under «Slik er tallene regnet ut»."
TABLE_HEADING = "Tabell med alle ukene i grafen"

# The legend kinds. The four week markers are the worksheet's kinds, so a tag and a marker
# of the same week have the same name.
SOLD, FORECAST, SCENARIO = "sold", "forecast", "scenario"
LEGEND_WORDS = {
    SOLD: "Solgt",
    worksheet.OUT: "Utsolgt uke, ikke brukt",
    worksheet.UNUSUAL: "Uvanlig uke, tatt med",
    worksheet.UNUSUAL_OUT: "Uvanlig uke, holdt utenfor",
    worksheet.SHIFT: "Nytt nivå",
    FORECAST: "Prognose",
    SCENARIO: "Optimistisk og pessimistisk scenario",
}


class LegendItem(NamedTuple):
    """One entry of the legend: its kind (which icon) and its words."""

    kind: str
    text: str


class WeekRow(NamedTuple):
    """One week of «Tabell med alle ukene i grafen»: its week, its units and its status."""

    week: str
    units: str
    status: str


class ChartTexts(NamedTuple):
    """The texts of the chart panel. A product without a sales week has only `no_sales`;
    without a forecast `captions` and `axis_forecast` are empty."""

    subtitle: str | None
    title: str | None
    summary: str | None
    note: str | None
    table_heading: str | None
    rows: tuple[WeekRow, ...]
    legend: tuple[LegendItem, ...]
    axis_history: tuple[str, ...]
    axis_forecast: tuple[str, ...]
    captions: tuple[str, ...]
    no_sales: str | None


def _legend(result):
    unusual = (
        worksheet.UNUSUAL
        if result.settings.unusual_weeks_included
        else worksheet.UNUSUAL_OUT
    )
    kinds = (SOLD, worksheet.OUT, unusual, worksheet.SHIFT, FORECAST, SCENARIO)
    return tuple(LegendItem(kind, LEGEND_WORDS[kind]) for kind in kinds)


def _subtitle(result):
    if result.history_length == 1:
        return "Salgshistorikk for den ene uken"
    text = (
        f"Salgshistorikk for alle {display.whole_number(result.history_length)} ukene"
    )
    if result.base_forecast is not None:
        text += " og prognose for de neste tre ukene"
    return text


def _summary(result, iso_year, iso_week):
    """The short description of the chart: the weeks shown, the weeks that have a marker
    and the forecast with its scenario range (UX-DR27). A sentence is left out when it
    does not apply."""
    length = result.history_length
    # A history that reaches before the recent period names the year on both ends.
    with_year = length > worksheet.SALES_ROWS
    last = display.week_label(iso_year, iso_week, with_year)
    if length == 1:
        parts = [f"Linjediagram over salg for {last}."]
    else:
        first = display.week_label(
            *worksheet.iso_week_at(result, 1, iso_year, iso_week), with_year
        )
        parts = [
            (
                f"Linjediagram over salg per uke, {display.whole_number(length)} uker, "
                f"fra {first} til {last}."
            )
        ]

    def weeks_of(positions):
        return worksheet.week_phrase(
            result,
            positions,
            iso_year,
            iso_week,
            worksheet.reaches_before_recent(result, positions),
        )

    markers = []
    if result.stockout_weeks:
        markers.append(f"Utsolgt: {weeks_of(result.stockout_weeks)}.")
    if result.unusual_weeks:
        units = and_list(
            display.whole_number(result.sales[position - 1])
            for position in result.unusual_weeks
        )
        used = (
            "tatt med i beregningen"
            if result.settings.unusual_weeks_included
            else "holdt utenfor beregningen"
        )
        markers.append(
            f"Uvanlig høyt salg: {weeks_of(result.unusual_weeks)} ({units}), {used}."
        )
    if result.level_shift_weeks:
        markers.append(f"Nytt nivå: {weeks_of(result.level_shift_weeks)}.")
    parts.extend(markers or [NO_MARKERS])

    if result.base_forecast is None:
        parts.append(NO_FORECAST)
    else:
        # Weeks 2 and 3 repeat week 1 until seasonal adjustment is built (FR-9, Epic 5),
        # so one value and one scenario range stand for all three weeks.
        week_1 = result.scenarios[0]
        weeks = display.week_list(horizon_weeks(iso_year, iso_week))
        parts.append(
            f"Prognose for {weeks}: {display.one_decimal(week_1.normal)} per uke, med "
            f"scenarioer fra {display.one_decimal(week_1.pessimistic)} til "
            f"{display.one_decimal(week_1.optimistic)}."
        )
    return " ".join(parts)


def _rows(result, iso_year, iso_week):
    """Every week of the chart, oldest first; the year on every week of a history that
    reaches before the recent period (UX-DR42). No tag says «brukt», which the chart does
    not show."""
    with_year = result.history_length > worksheet.SALES_ROWS
    return tuple(
        WeekRow(
            display.week_item(
                *worksheet.iso_week_at(result, position, iso_year, iso_week), with_year
            ),
            display.whole_number(result.sales[position - 1]),
            " ".join(tag.text for tag in worksheet.status_tags(result, position, ())),
        )
        for position in range(1, result.history_length + 1)
    )


def _captions(result):
    # Week 1 stands for all three weeks until seasonal adjustment is built (FR-9, Epic 5); see
    # the note in `_summary`.
    week_1 = result.scenarios[0]
    return (
        f"Optimistisk {display.one_decimal(week_1.optimistic)}",
        f"Normal {display.one_decimal(week_1.normal)}",
        f"Pessimistisk {display.one_decimal(week_1.pessimistic)}",
    )


def chart_texts(result, product_name, iso_year, iso_week):
    """The texts of the chart of a product whose company has its latest data week in the
    given ISO year and week. A product without any sales week needs no ISO week."""
    if not result.history_length:
        return ChartTexts(
            None, None, None, None, None, (), (), (), (), (), worksheet.NO_SALES_WEEKS
        )

    forecast = result.base_forecast is not None
    axis_history = tuple(
        display.axis_week_label(
            *worksheet.iso_week_at(result, position, iso_year, iso_week)
        )
        for position in range(1, result.history_length + 1)
    )
    title = (
        f"Salg per uke og prognose for {product_name}"
        if forecast
        else f"Salg per uke for {product_name}"
    )
    return ChartTexts(
        _subtitle(result),
        title,
        _summary(result, iso_year, iso_week),
        NOTE,
        TABLE_HEADING,
        _rows(result, iso_year, iso_week),
        _legend(result),
        axis_history,
        tuple(
            display.axis_week_label(*week) for week in horizon_weeks(iso_year, iso_week)
        )
        if forecast
        else (),
        _captions(result) if forecast else (),
        None,
    )
