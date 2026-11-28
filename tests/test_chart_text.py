"""The wording of the chart «Hva skjer med salget?» (Story 2.10).

FR-15 to FR-17, FR-25, NFR-7, NFR-11, AD-3, AD-4, UX-DR26, UX-DR27, UX-DR42. The values come
from the reference spreadsheet for every example that states them (AD-17); the sentences of
the Message Catalogue are written out, as the catalogue fixes them. The tests use no database.
"""

from pathlib import Path

import answer_key_reader as reader
from test_chart import (
    EVERY_MARKER,
    EVERY_MARKER_STOCKOUTS,
    result_of_case,
    result_of_units,
)

from explanation import chart as texts
from explanation import worksheet
from forecasting import display

LATEST = (2026, 45)
CASES = {row["case"]: row for row in reader.cases()}


def texts_of(result, latest=LATEST, name="Strøsand 25 kg"):
    return texts.chart_texts(result, name, *latest)


def every_marker(**changes):
    return result_of_units(EVERY_MARKER, EVERY_MARKER_STOCKOUTS, **changes)


# The summary: UX-DR27, NFR-11.


def test_the_summary_of_a_product_with_every_marker_type_is_fixed():
    """UX-DR27, NFR-11: the weeks shown, the stockout, unusual and level-shift weeks and
    the forecast with its scenario range, in the wording of the catalogue. The history
    reaches before the recent period, so the year stands on both ends, and the marked weeks
    lie in the recent period, so they carry none. The forecast is the mean of the last three
    weeks, 31, 32 and 12, which are calculation weeks, and the scenarios are 10 % either way."""
    written = texts_of(every_marker())

    assert written.summary == (
        "Linjediagram over salg per uke, 40 uker, fra uke 6/2026 til uke 45/2026. "
        "Utsolgt: uke 36 og 37. "
        "Uvanlig høyt salg: uke 39 (40), tatt med i beregningen. "
        "Nytt nivå: uke 42, 43 og 44. "
        "Prognose for uke 46, 47 og 48: 25,0 per uke, med scenarioer fra 22,5 til 27,5."
    )


def test_the_summary_of_the_example_has_the_values_of_the_spreadsheet():
    """FR-10, UX-DR27 (E1, E3): a history with no marked week says so, and the forecast and
    the scenarios are the ones the spreadsheet states."""
    row = CASES["E3"]
    written = texts_of(result_of_case("E1"))

    assert written.summary == (
        "Linjediagram over salg per uke, 8 uker, fra uke 38 til uke 45. "
        "Ingen uker er utsolgte, uvanlige eller nytt nivå. "
        f"Prognose for uke 46, 47 og 48: {display.one_decimal(row['normal'])} per uke, "
        f"med scenarioer fra {display.one_decimal(row['pessimistic'])} til "
        f"{display.one_decimal(row['optimistic'])}."
    )
    assert written.captions == (
        f"Optimistisk {display.one_decimal(row['optimistic'])}",
        f"Normal {display.one_decimal(row['normal'])}",
        f"Pessimistisk {display.one_decimal(row['pessimistic'])}",
    )


def test_an_unusual_week_that_is_left_out_is_named_as_left_out():
    """FR-16 (E8): the summary follows the setting, and several unusual weeks share one
    sentence with their units in the same order."""
    included = texts_of(result_of_case("E8 (included)")).summary
    left_out = texts_of(result_of_case("E8 (excluded)")).summary
    units = [w.units_sold for w in CASES["E8 (included)"]["sales"]]

    expected = f"Uvanlig høyt salg: uke 43 og 44 ({units[3]} og {units[4]}), "
    assert expected + "tatt med i beregningen." in included
    assert expected + "holdt utenfor beregningen." in left_out


def test_a_product_without_a_forecast_says_so_and_has_no_forecast_text():
    """UX-DR10 (E11 a): the weeks that exist, and «Ingen prognose for dette produktet.»"""
    written = texts_of(result_of_case("E11 a"))

    assert written.summary.endswith(
        "Utsolgt: uke 44. Ingen prognose for dette produktet."
    )
    assert written.captions == () and written.axis_forecast == ()
    assert written.subtitle == "Salgshistorikk for alle 3 ukene"
    assert written.title == "Salg per uke for Strøsand 25 kg"


def test_one_week_is_in_the_singular():
    """FR-25, UX-DR27: one week is written in the singular."""
    written = texts_of(result_of_units([12]))

    assert written.summary.startswith("Linjediagram over salg for uke 45. ")
    assert written.subtitle == "Salgshistorikk for den ene uken"
    assert written.rows == (texts.WeekRow("45", "12", ""),)


def test_a_history_with_a_new_year_names_the_years_on_both_ends():
    """UX-DR42: 104 weeks reach back to 2024, and the first week of a year carries it."""
    written = texts_of(result_of_units([10 + n % 3 for n in range(104)]))

    assert "fra uke 46/2024 til uke 45/2026." in written.summary
    assert written.subtitle == (
        "Salgshistorikk for alle 104 ukene og prognose for de neste tre ukene"
    )


def test_a_history_inside_the_recent_period_names_no_year_but_at_new_year():
    """UX-DR42: eight weeks to the first week of 2027 name no year but that of the new
    year, which always carries it."""
    written = texts_of(result_of_case("E1"), latest=(2027, 1))

    assert "8 uker, fra uke 47 til uke 1/2027." in written.summary


# The title, the subtitle and the legend: NFR-7, UX-DR26.


def test_the_title_names_the_product_and_the_forecast_when_there_is_one():
    """NFR-11, UX-DR27 (E1): the title names the product, and says «og prognose» only when
    the product has a forecast."""
    assert texts_of(result_of_case("E1")).title == (
        "Salg per uke og prognose for Strøsand 25 kg"
    )


def test_the_legend_has_every_marker_type_with_or_without_such_weeks():
    """UX-DR26: «Solgt», «Utsolgt uke, ikke brukt», «Uvanlig uke, tatt med», «Nytt
    nivå», «Prognose» and the scenarios, also for a product with no marked week."""
    plain = texts_of(result_of_case("E1")).legend

    assert [item.text for item in plain] == [
        "Solgt",
        "Utsolgt uke, ikke brukt",
        "Uvanlig uke, tatt med",
        "Nytt nivå",
        "Prognose",
        "Optimistisk og pessimistisk scenario",
    ]
    assert texts_of(every_marker()).legend == plain


def test_the_legend_says_held_out_when_the_setting_leaves_unusual_weeks_out():
    """FR-16, NFR-7: the entry and its kind follow the setting, so its icon is the hollow
    triangle."""
    result = result_of_case("E8 (excluded)")
    legend = texts_of(result).legend

    assert result.settings.unusual_weeks_included is False
    assert [item.text for item in legend][2] == "Uvanlig uke, holdt utenfor"
    assert legend[2].kind == worksheet.UNUSUAL_OUT
    assert texts_of(result_of_case("E8 (included)")).legend[2].kind == worksheet.UNUSUAL


def test_the_kinds_and_the_words_of_the_marker_legend_are_the_worksheets_own():
    """NFR-7: a tag and a marker of the same week are named alike, so the chart, the tags
    and the table cannot disagree."""
    legend = {
        item.kind: item.text
        for item in texts_of(result_of_case("E8 (included)")).legend
    }

    assert worksheet.OUT in legend and worksheet.SHIFT in legend
    for kind in (worksheet.OUT, worksheet.SHIFT):
        assert worksheet.WORDS[kind] in legend[kind].lower()


# The table of weeks: NFR-11.


def test_the_table_has_every_week_oldest_first_with_the_status_of_the_tags():
    """NFR-11: one row per week, the tag words of the worksheet, and no «brukt»."""
    rows = texts_of(every_marker()).rows

    assert len(rows) == len(EVERY_MARKER)
    assert [row.units for row in rows] == [str(units) for units in EVERY_MARKER]
    by_week = {row.week: row.status for row in rows}
    assert by_week["36/2026"] == by_week["37/2026"] == "utsolgt"
    assert by_week["39/2026"] == "uvanlig"
    assert {by_week[f"{week}/2026"] for week in (42, 43, 44)} == {"nytt nivå"}
    assert {row.status for row in rows} == {"", "utsolgt", "uvanlig", "nytt nivå"}
    assert "brukt" not in " ".join(row.status for row in rows)


def test_the_table_says_held_out_for_an_unusual_week_the_setting_leaves_out():
    """FR-16, NFR-11 (E8): the table says «holdt utenfor» for an unusual week that the setting leaves out."""
    rows = texts_of(result_of_case("E8 (excluded)")).rows

    assert [row.status for row in rows if row.status] == ["uvanlig, holdt utenfor"] * 2


def test_the_table_writes_the_year_only_when_the_history_reaches_before_the_recent_period():
    """UX-DR42, NFR-11: a history that stays within the recent period writes the week alone,
    and a longer one writes the year on every week."""
    short = texts_of(result_of_case("E1")).rows
    long = texts_of(result_of_units([10 + n % 3 for n in range(104)])).rows

    assert [row.week for row in short] == [str(week) for week in range(38, 46)]
    assert long[0].week == "46/2024" and long[-1].week == "45/2026"


def test_the_note_and_the_disclosure_have_their_catalogue_words():
    """NFR-11, UX-DR27: the note and the disclosure have their catalogue words."""
    written = texts_of(result_of_case("E1"))

    assert written.note == (
        "Tallene i diagrammet står i tabellene under «Slik er tallene regnet ut»."
    )
    assert written.table_heading == "Tabell med alle ukene i grafen"


# The axis labels: UX-DR26.


def test_the_axis_labels_are_the_week_numbers_and_the_year_at_new_year():
    """UX-DR26 (E1): the axis labels are the week numbers, and the year at New Year."""
    written = texts_of(result_of_case("E1"), latest=(2026, 52))

    assert written.axis_history == ("45", "46", "47", "48", "49", "50", "51", "52")
    assert written.axis_forecast == ("53", "1/2027", "2")


def test_a_product_without_a_sales_week_has_only_its_sentence():
    """FR-8: no chart, legend or table, and no ISO week is needed."""
    result = result_of_units([])
    written = texts.chart_texts(result, "P", None, None)

    assert written.no_sales == "Produktet har ingen salgsuker."
    assert not (written.summary or written.legend or written.rows or written.title)


def test_every_fixed_phrase_of_the_chart_is_in_the_message_catalogue():
    """AD-4: the catalogue is the copy source, so each fixed sentence, label and legend
    word that the code writes stands in EXPERIENCE.md as well."""
    spine = Path(__file__).resolve().parents[1] / "_bmad-output" / "planning-artifacts"
    catalogue = next((spine / "ux-designs").glob("*/EXPERIENCE.md")).read_text(
        encoding="utf-8"
    )
    phrases = [
        texts.NO_FORECAST,
        texts.NO_MARKERS,
        texts.NOTE,
        texts.TABLE_HEADING,
        *texts.LEGEND_WORDS.values(),
        "Salgshistorikk for den ene uken",
        "Linjediagram over salg per uke, ",
        "Linjediagram over salg for uke ",
        "Uvanlig høyt salg: uke ",
        "Nytt nivå: uke ",
        "Utsolgt: uke ",
        "Prognose for uke ",
        "Salg per uke og prognose for ",
        "Salg per uke for ",
        "De neste tre ukene",
        "Siste 12 uker",
        "Enheter per uke",
        "Diagram over salg og prognose",
        "Alle ukene i diagrammet med salg og status",
    ]
    assert [p for p in phrases if p not in catalogue] == []
