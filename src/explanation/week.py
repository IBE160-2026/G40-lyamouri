"""The wording of «Denne uken» and of the review of the week's products (AD-4; FR-24,
UX-DR9, UX-DR19, UX-DR32 to UX-DR36).

Every sentence follows the EXPERIENCE.md Message Catalogue word for word. The labels of
the four week figures, the progress text and the button come ready in singular and
plural, so the templates only place them. Counts and weeks are written through
`forecasting/display.py` (AD-3). Only the standard library and `forecasting/` are
imported (AD-1).
"""

from dataclasses import dataclass

from explanation.product_list import ORDER_SOON, WITHOUT_FORECAST
from forecasting import display, trust
from forecasting.horizon import horizon_weeks

TITLE = "Denne uken"
# UX-DR44: the skip link that leads to the `main` holding «Denne uken», as «Gå til produktet» leads to the product on a product screen.
SKIP_LINK = "Gå til Denne uken"

# UX-DR32: the two steps of the path while FR-30 is not built; step 1 is current on the
# overview and step 2 opens the first product of the review.
PATH = (
    (
        "Se hva som haster",
        "Produktene som bør bestilles snart, står øverst i listen, med lavest uker dekning først.",
    ),
    (
        "Gå gjennom produktene",
        "Sjekk forslaget, tilliten og utregningen for hvert produkt.",
    ),
)

# UX-DR9: the trust legend, in the order of the labels with their fixed conditions.
LEGEND_TITLE = "Slik leser du tillitsmerket"
LEGEND = (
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

# UX-DR34: a long group is drawn with at most this many segments.
SEGMENT_LIMIT = 8
DONE = "done"
CURRENT = "now"
REST = "rest"
PROGRESS_INTRO = "Gå gjennom produktene"
PROGRESS_TAILS = {
    ORDER_SOON: "som bør bestilles snart",
    WITHOUT_FORECAST: "uten prognose",
}

# UX-DR35: the navigation around the previous and the next product.
NEIGHBOUR_LABEL = "Forrige og neste produkt"

# UX-DR19, UX-DR36: the search field, the state without a match and the keyboard hint.
SEARCH_LABEL = "Søk i produktene"
SEARCH_PLACEHOLDER = "Varenummer eller navn"
NO_MATCH = "Ingen produkter passer søket."
SHOW_ALL = "Vis alle produkter"
HINT_ARROWS = "forrige og neste produkt"
HINT_ENTER = "åpner produktet"


@dataclass(frozen=True)
class Figure:
    """One of the four week figures: the number and its label (UX-DR33)."""

    number: str
    label: str


@dataclass(frozen=True)
class Progress:
    """The place of a product in the review sequence: the text and the kind of each
    segment (UX-DR34)."""

    text: str
    segments: tuple[str, ...]


def lead(iso_year, iso_week):
    """The line below «Denne uken»: the week of the order and the last week of the
    sales, or None for a company without a sales week, where there is no week to name."""
    if iso_year is None or iso_week is None:
        return None
    order_week = display.week_label(*horizon_weeks(iso_year, iso_week)[0])
    sales_week = display.week_label(iso_year, iso_week)
    return (
        f"Bestillingsforslag for neste uke, {order_week}. "
        f"Tallene bygger på salget til og med {sales_week}."
    )


def _plural(count, singular, plural):
    return singular if count == 1 else plural


def figures(week_figures):
    """The four figures of «Denne uken» with their labels, in the order of UX-DR33. A
    count of 0 takes the plural."""
    return (
        Figure(
            display.whole_number(week_figures.order_soon),
            _plural(
                week_figures.order_soon,
                "produkt bør bestilles snart",
                "produkter bør bestilles snart",
            ),
        ),
        Figure(
            display.whole_number(week_figures.units_suggested),
            _plural(
                week_figures.units_suggested,
                "enhet foreslått totalt",
                "enheter foreslått totalt",
            ),
        ),
        Figure(
            display.whole_number(week_figures.without_forecast),
            _plural(
                week_figures.without_forecast,
                "produkt uten prognose",
                "produkter uten prognose",
            ),
        ),
        Figure(
            display.whole_number(week_figures.with_warning),
            _plural(
                week_figures.with_warning,
                "produkt med varsel",
                "produkter med varsel",
            ),
        ),
    )


def start_label(name):
    """The primary button of the review: «Start med Isskrape»."""
    return f"Start med {name}"


def segments(place, count):
    """The segments of the progress bar for the product at `place` (1 to `count`) of a
    group of `count` products. A group of up to SEGMENT_LIMIT products has one segment
    for each; a longer one has SEGMENT_LIMIT, and the current one stands at
    floor((place − 1) × SEGMENT_LIMIT / count). The segments before it are done."""
    if not 1 <= place <= count:
        raise ValueError(f"place {place} is not within 1 to {count}")
    if count <= SEGMENT_LIMIT:
        total, current = count, place - 1
    else:
        total, current = SEGMENT_LIMIT, (place - 1) * SEGMENT_LIMIT // count
    return tuple(
        DONE if index < current else CURRENT if index == current else REST
        for index in range(total)
    )


def progress(group, place, count):
    """The progress of a product in `group` (`ORDER_SOON` or `WITHOUT_FORECAST`), at
    `place` of `count`: «Gå gjennom produktene: produkt 2 av 4 som bør bestilles snart»."""
    text = (
        f"{PROGRESS_INTRO}: produkt {display.whole_number(place)} av "
        f"{display.whole_number(count)} {PROGRESS_TAILS[group]}"
    )
    return Progress(text, segments(place, count))
