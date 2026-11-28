"""The wording of «Denne uken», the progress and the search (Story 2.11).

FR-2, FR-24, UX-DR9, UX-DR19, UX-DR32 to UX-DR36, AD-4. The texts are written out, as
the EXPERIENCE.md Message Catalogue and the epic fix them.
"""

import pytest

from explanation import product_list, week
from forecasting import trust
from forecasting.overview import WeekFigures
from web import search


def test_the_line_below_the_title_names_the_week_to_order_for_and_the_last_week_sold():
    """UX-DR9: «Bestillingsforslag for neste uke, uke [46]. Tallene bygger på salget til og
    med uke [45].», with the weeks from the latest data week."""
    assert week.lead(2026, 45) == (
        "Bestillingsforslag for neste uke, uke 46. "
        "Tallene bygger på salget til og med uke 45."
    )


def test_the_line_gives_the_year_to_the_first_week_of_a_new_year():
    """UX-DR9, AD-3: the last week of a year is followed by week 1 of the next, and a first
    week always carries its year, as everywhere else. 2025 has 52 ISO weeks and 2026 has
    53."""
    assert week.lead(2025, 52) == (
        "Bestillingsforslag for neste uke, uke 1/2026. "
        "Tallene bygger på salget til og med uke 52."
    )
    assert week.lead(2026, 52).startswith("Bestillingsforslag for neste uke, uke 53. ")
    assert week.lead(2026, 53).startswith(
        "Bestillingsforslag for neste uke, uke 1/2027. "
    )
    assert week.lead(2027, 1).endswith("til og med uke 1/2027.")


def test_the_line_is_left_out_for_a_company_without_a_sales_week():
    """UX-DR9, AD-8: there is no week to name, so there is no line."""
    assert week.lead(None, None) is None


def test_the_path_has_the_two_steps_of_the_catalogue_until_the_combined_overview_exists():
    """UX-DR32, FR-30 (Should, not built): two steps, with the titles and the meta lines
    of the spine."""
    assert week.PATH == (
        (
            "Se hva som haster",
            "Produktene som bør bestilles snart, står øverst i listen, med lavest uker dekning først.",
        ),
        (
            "Gå gjennom produktene",
            "Sjekk forslaget, tilliten og utregningen for hvert produkt.",
        ),
    )


def test_the_four_figures_have_their_labels_in_the_plural():
    """UX-DR33, AD-4: the number and the label of each figure, in the order of the spine."""
    figures = week.figures(WeekFigures(4, 31, 2, 5))

    assert [(figure.number, figure.label) for figure in figures] == [
        ("4", "produkter bør bestilles snart"),
        ("31", "enheter foreslått totalt"),
        ("2", "produkter uten prognose"),
        ("5", "produkter med varsel"),
    ]


def test_every_figure_takes_the_singular_for_one_and_the_plural_for_zero():
    """UX-DR33, UX-DR45, AD-4: «1 produkt bør bestilles snart» and «1 enhet foreslått
    totalt», and 0 is plural: nothing to order soon gives the first figure 0."""
    one = week.figures(WeekFigures(1, 1, 1, 1))
    zero = week.figures(WeekFigures(0, 0, 0, 0))

    assert [(figure.number, figure.label) for figure in one] == [
        ("1", "produkt bør bestilles snart"),
        ("1", "enhet foreslått totalt"),
        ("1", "produkt uten prognose"),
        ("1", "produkt med varsel"),
    ]
    assert [(figure.number, figure.label) for figure in zero] == [
        ("0", "produkter bør bestilles snart"),
        ("0", "enheter foreslått totalt"),
        ("0", "produkter uten prognose"),
        ("0", "produkter med varsel"),
    ]


def test_a_figure_above_a_thousand_is_written_through_the_display_module():
    """AD-3: the number goes through `display.whole_number`, so a thousand reads as the
    display module writes it and not as Python does."""
    assert week.figures(WeekFigures(1, 1234, 0, 0))[1].number == "1234"


def test_the_button_names_the_first_product():
    """UX-DR9: «Start med Isskrape»."""
    assert week.start_label("Isskrape") == "Start med Isskrape"


def test_the_legend_has_the_three_labels_with_the_conditions_of_the_spine():
    """UX-DR9: «Slik leser du tillitsmerket» with the labels in the order high, middle,
    low and their fixed conditions."""
    assert week.LEGEND_TITLE == "Slik leser du tillitsmerket"
    assert week.LEGEND == (
        (
            trust.HOY,
            "Minst 104 uker salgshistorikk, minst 100 gyldige uker og ingen varsler.",
        ),
        (
            trust.MIDDELS,
            "Minst ett varsel, kortere salgshistorikk enn 104 uker eller færre enn 100 gyldige uker.",
        ),
        (trust.LAV, "Ingen prognose, eller færre enn 12 gyldige uker."),
    )


@pytest.mark.parametrize(
    ("group", "place", "count", "text"),
    [
        (
            product_list.ORDER_SOON,
            2,
            4,
            "Gå gjennom produktene: produkt 2 av 4 som bør bestilles snart",
        ),
        (
            product_list.ORDER_SOON,
            1,
            1,
            "Gå gjennom produktene: produkt 1 av 1 som bør bestilles snart",
        ),
        (
            product_list.WITHOUT_FORECAST,
            1,
            1,
            "Gå gjennom produktene: produkt 1 av 1 uten prognose",
        ),
        (
            product_list.WITHOUT_FORECAST,
            3,
            7,
            "Gå gjennom produktene: produkt 3 av 7 uten prognose",
        ),
    ],
)
def test_the_progress_text_names_the_place_within_its_group(group, place, count, text):
    """UX-DR34: «produkt [2] av [4] som bør bestilles snart», then «produkt [1] av [1]
    uten prognose», with the start «Gå gjennom produktene: » in both groups (decision 3)."""
    assert week.progress(group, place, count).text == text


def test_a_group_of_up_to_eight_has_one_segment_for_each_product():
    """UX-DR34 (decision 2): one segment per product, the ones before the current one
    done, the current one blue and the rest plain."""
    assert week.segments(2, 4) == (week.DONE, week.CURRENT, week.REST, week.REST)
    assert week.segments(1, 1) == (week.CURRENT,)
    assert week.segments(4, 4) == (week.DONE, week.DONE, week.DONE, week.CURRENT)
    assert week.segments(8, 8) == (week.DONE,) * 7 + (week.CURRENT,)


def test_a_group_of_more_than_eight_has_eight_segments_with_the_current_one_by_proportion():
    """UX-DR34 (decision 2): eight segments from the ninth product on, the current one at
    floor((place − 1) × 8 / count); the 25th of 30 is at 6."""
    nine = [week.segments(place, 9).index(week.CURRENT) for place in range(1, 10)]
    assert nine == [0, 0, 1, 2, 3, 4, 5, 6, 7]
    thirty = week.segments(25, 30)
    assert len(thirty) == 8
    assert thirty.index(week.CURRENT) == 6
    assert thirty[:6] == (week.DONE,) * 6
    assert thirty[7] == week.REST
    assert week.segments(1, 30).index(week.CURRENT) == 0
    assert week.segments(30, 30).index(week.CURRENT) == 7


def test_the_segments_always_hold_exactly_one_current_product():
    """UX-DR34: for every place of every group size up to 40 there is one current
    segment, never more than eight segments, and the done ones come first."""
    for count in range(1, 41):
        for place in range(1, count + 1):
            kinds = week.segments(place, count)
            assert kinds.count(week.CURRENT) == 1
            assert len(kinds) == min(count, week.SEGMENT_LIMIT)
            assert list(kinds) == sorted(
                kinds, key=(week.DONE, week.CURRENT, week.REST).index
            )


@pytest.mark.parametrize(("place", "count"), [(0, 3), (4, 3), (1, 0)])
def test_a_place_outside_the_group_is_refused(place, count):
    """UX-DR34: a place that is not within its group is a fault, not a bar."""
    with pytest.raises(ValueError, match="not within"):
        week.segments(place, count)


def test_the_search_texts_follow_the_catalogue():
    """UX-DR19, UX-DR36: the label, the state without a match, its link and the two
    halves of the keyboard hint."""
    assert week.SEARCH_LABEL == "Søk i produktene"
    assert week.NO_MATCH == "Ingen produkter passer søket."
    assert week.SHOW_ALL == "Vis alle produkter"
    assert week.NEIGHBOUR_LABEL == "Forrige og neste produkt"
    assert week.HINT_ARROWS == "forrige og neste produkt"
    assert week.HINT_ENTER == "åpner produktet"


# The search.


@pytest.mark.parametrize(
    ("raw", "text"),
    [(None, ""), ("", ""), ("   ", ""), ("  iss ", "iss"), ("a" * 150, "a" * 100)],
)
def test_a_search_is_trimmed_and_cut(raw, text):
    """UX-DR19 (decision 5): the text is trimmed, empty when there is none, and cut at 100
    characters, which no product number or name reaches."""
    assert search.search_text(raw) == text


@pytest.mark.parametrize(
    ("text", "number", "name", "found"),
    [
        ("", "10007", "Isskrape", True),
        ("iss", "10007", "Isskrape", True),
        ("ISSKR", "10007", "Isskrape", True),
        ("krape", "10007", "Isskrape", True),
        ("10007", "10007", "Isskrape", True),
        ("007", "10007", "Isskrape", True),
        ("strø", "10012", "Strøsand 25 kg", True),
        ("STRØSAND", "10012", "Strøsand 25 kg", True),
        ("25 kg", "10012", "Strøsand 25 kg", True),
        ("sand 25", "10012", "Strøsand 25 kg", True),
        ("hammer", "10007", "Isskrape", False),
        ("10012", "10007", "Isskrape", False),
        ("isskrapen", "10007", "Isskrape", False),
        ("is krape", "10007", "Isskrape", False),
    ],
)
def test_a_product_matches_when_its_number_or_name_contains_the_text(
    text, number, name, found
):
    """UX-DR19, FR-2 (decision 5): the number or any part of the name, without regard to
    case, also for æ, ø and å; a part of the text that is not in either does not match."""
    assert search.matches(text, number, name) is found
