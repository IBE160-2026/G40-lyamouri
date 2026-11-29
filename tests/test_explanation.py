"""The template explanation «Forklaring» (Story 2.12).

FR-26, FR-27, AG-1, AG-2, SM-6, AD-4, AD-5, UX-DR31. The explanation of the demo product is
compared with the example of EXPERIENCE.md, read from the file, and the figures behind each
case come from the reference spreadsheet or from histories built here (AD-17). The expected
sentences are written out, as a snapshot of each template. The allowed numbers are made
from the result on their own, not from the explanation's own values. No database is used,
except for the products of the two seed companies.
"""

import dataclasses
import re
import string
from pathlib import Path

import answer_key_reader as reader
import pytest

from explanation import explanation
from explanation import trust as trust_texts
from forecasting import display, trust
from forecasting import forecast as core
from forecasting.horizon import horizon_weeks, week_at_position
from forecasting.settings import EXPONENTIAL_SMOOTHING, MOVING_AVERAGE, ForecastSettings
from forecasting.weeks import Week

# The latest data week of Testbedrift A (UX-DR46): position 104 is week 45 of 2026.
LATEST = (2026, 45)
CATALOGUE = (
    Path(__file__).resolve().parents[1]
    / "_bmad-output/planning-artifacts/ux-designs/ux-G40-lyamouri-2026-11-15"
    / "EXPERIENCE.md"
)
NUMBER = re.compile(r"\d+(?:,\d+)?")
# The fixed numbers of the rules that a warning, a note or a reason may name (FR-27).
FIXED_NUMBERS = {"1", "2", "3", "8", "12", "100", "104"}
CASES = {row["case"]: row for row in reader.cases()}


def weeks_of(units, stockouts=()):
    return [Week(sold, number in stockouts) for number, sold in enumerate(units, 1)]


def result_of(units, stockouts=(), stock=4, **changes):
    settings = dataclasses.replace(ForecastSettings(), **changes)
    return core.forecast_product(weeks_of(units, stockouts), stock, settings)


def steady(length=104, units=10, spikes=None):
    spikes = spikes or {}
    return [spikes.get(position, units) for position in range(1, length + 1)]


def demo_row():
    return next(row for row in reader.products() if row["product"] == "Strøsand 25 kg")


def demo_result(**changes):
    row = demo_row()
    settings = dataclasses.replace(ForecastSettings(), **changes)
    return core.forecast_product(
        [Week(w.units_sold, w.stockout) for w in row["sales"]],
        row["stock_on_hand"],
        settings,
    )


def text_of(result, latest=LATEST):
    return explanation.explanation_text(result, *latest)


def keys_of(result, latest=LATEST):
    return [sentence.key for sentence in explanation.explain(result, *latest)]


def normal(text):
    """The no-break spaces of the display read as spaces, as the catalogue writes them."""
    return text.replace(display.NO_BREAK_SPACE, " ")


def catalogue_example():
    """The example for Strøsand 25 kg in the «Explanation» section of EXPERIENCE.md."""
    section = CATALOGUE.read_text(encoding="utf-8").split("## Explanation", 1)[1]
    marker = "as in the mockup: «"
    start = section.index(marker) + len(marker)
    return section[start : section.index("»\n", start)]


def test_the_demo_product_has_the_example_of_the_catalogue():
    """FR-26, UX-DR31: the text for «Strøsand 25 kg» equals the example in EXPERIENCE.md."""
    assert normal(text_of(demo_result())) == catalogue_example()


def test_the_same_result_gives_the_same_text():
    """FR-26: the explanation is written twice from the same result, and the text is equal."""
    result = demo_result()

    assert text_of(result) == text_of(result)
    assert explanation.explain(result, *LATEST) == explanation.explain(result, *LATEST)


def test_the_sentences_come_in_the_order_of_fr_26():
    """FR-26, UX-DR31: method, calculation weeks and week forecasts, weeks left out,
    warnings and notes, the order calculation, the weeks of cover, the label and its
    reason, then the scenarios."""
    assert keys_of(demo_result()) == [
        "method_moving_average",
        "week_forecasts",
        "left_out_stockout",
        "unusual_included",
        "note_flat_weeks",
        "order",
        "weeks_of_cover",
        "confidence",
        "scenarios",
    ]


# The histories behind the snapshots: a name, how to build the result, and the latest data
# week. «steady» is 104 weeks of 10 units, so the label is high with nothing to report.
BUILDERS = {
    "demo": (lambda: demo_result(), LATEST),
    "demo_excluded": (lambda: demo_result(unusual_weeks_included=False), LATEST),
    "demo_smoothing": (
        lambda: demo_result(method=EXPONENTIAL_SMOOTHING),
        LATEST,
    ),
    "steady": (lambda: result_of(steady()), LATEST),
    "steady_covered": (lambda: result_of(steady(), stock=100), LATEST),
    "no_sales_expected": (lambda: result_of(steady(units=0), stock=3), LATEST),
    "new_year": (lambda: result_of(steady(60), stockouts=(1, 2, 59)), (2026, 52)),
    "old_data": (
        lambda: result_of(steady(60), stockouts=tuple(range(52, 61))),
        LATEST,
    ),
    "few_valid_weeks": (lambda: result_of(steady(2), stock=3), LATEST),
    "few_calculation_weeks": (lambda: result_of(steady(10), window=12), LATEST),
    "few_calculation_weeks_old": (
        lambda: result_of(steady(14), stockouts=tuple(range(5, 15)), window=12),
        LATEST,
    ),
    "no_sales_week": (lambda: result_of([], stock=3), (None, None)),
    "few_calculation_weeks_unusual": (
        lambda: result_of(steady(10, spikes={10: 30}), window=12),
        LATEST,
    ),
    "level_shift": (
        lambda: result_of(
            steady(spikes={100: 30, 101: 31, 102: 32, 103: 33, 104: 34}), stock=2
        ),
        LATEST,
    ),
    "two_unusual_excluded": (
        lambda: result_of(
            steady(spikes={100: 30, 102: 31}), unusual_weeks_included=False
        ),
        LATEST,
    ),
    "short_history": (lambda: result_of(steady(60)), LATEST),
    "eleven_valid_weeks": (lambda: result_of(steady(11)), LATEST),
    "ninety_nine_valid_weeks": (
        lambda: result_of(steady(), stockouts=(1, 2, 3, 4, 5)),
        LATEST,
    ),
    "unusual_excluded_no_forecast": (
        lambda: result_of(
            steady(10, spikes={10: 30}), window=12, unusual_weeks_included=False
        ),
        LATEST,
    ),
    "crowded": (
        lambda: result_of(
            steady(spikes={94: 30}),
            stockouts=tuple(range(96, 105)),
            unusual_weeks_included=False,
        ),
        LATEST,
    ),
    "stock_zero": (lambda: result_of(steady(), stock=0), LATEST),
    "one_valid_week": (lambda: result_of(steady(1), stock=3), LATEST),
}
# One snapshot for every template: the case, the key of the sentence and its exact text.
SNAPSHOTS = [
    (
        "demo",
        "method_moving_average",
        "Prognosen bruker glidende gjennomsnitt over de 3 siste ukene brukt i beregningen.",
    ),
    (
        "demo_smoothing",
        "method_exponential_smoothing",
        (
            "Prognosen bruker eksponentiell glatting med faktor 0,3 over de 102 ukene brukt "
            "i beregningen."
        ),
    ),
    ("demo", "week_forecasts", "Det gir 14,3 per uke for uke 46, 47 og 48."),
    (
        "new_year",
        "week_forecasts",
        "Det gir 10,0 per uke for uke 53, 1/2027 og 2/2027.",
    ),
    (
        "few_valid_weeks",
        "no_forecast",
        (
            "Det finnes ingen prognose for dette produktet. Produktet har 2 gyldige uker. "
            "Prognose regner ut en prognose når produktet har minst 3 gyldige uker."
        ),
    ),
    (
        "one_valid_week",
        "no_forecast",
        (
            "Det finnes ingen prognose for dette produktet. Produktet har 1 gyldig uke. "
            "Prognose regner ut en prognose når produktet har minst 3 gyldige uker."
        ),
    ),
    (
        "few_calculation_weeks",
        "no_forecast",
        (
            "Det finnes ingen prognose for dette produktet. Glidende gjennomsnitt over 12 "
            "uker trenger 12 uker brukt i beregningen. Produktet har 10."
        ),
    ),
    (
        "demo",
        "left_out_stockout",
        "Uke 38 og 39 er holdt utenfor fordi varen var utsolgt.",
    ),
    (
        "new_year",
        "left_out_stockout",
        "Uke 45/2025, 46/2025 og 51 er holdt utenfor fordi varen var utsolgt.",
    ),
    (
        "demo_excluded",
        "left_out_unusual",
        "Uke 42 er holdt utenfor fordi salget var uvanlig høyt.",
    ),
    (
        "unusual_excluded_no_forecast",
        "left_out_unusual",
        "Uke 45 er holdt utenfor fordi salget var uvanlig høyt.",
    ),
    (
        "two_unusual_excluded",
        "left_out_unusual",
        "Uke 41 og 43 er holdt utenfor fordi salget var uvanlig høyt.",
    ),
    ("steady", "left_out_none", "Ingen uker er holdt utenfor beregningen."),
    (
        "demo",
        "unusual_included",
        "Det er 1 uvanlig uke de siste 12 ukene, og uvanlige uker tas med i beregningen.",
    ),
    (
        "two_unusual_excluded",
        "unusual_excluded",
        (
            "Det er 2 uvanlige uker de siste 12 ukene, og uvanlige uker holdes utenfor "
            "beregningen."
        ),
    ),
    (
        "few_calculation_weeks_unusual",
        "unusual",
        "Det er 1 uvanlig uke de siste 12 ukene.",
    ),
    (
        "old_data",
        "old_data",
        "Det har gått 9 uker siden siste gyldige uke, så prognosen bygger på gamle data.",
    ),
    (
        "few_calculation_weeks_old",
        "old_data_no_forecast",
        "Det har gått 10 uker siden siste gyldige uke.",
    ),
    (
        "demo",
        "note_flat_weeks",
        (
            "Uke 2 og 3 viser samme tall som uke 1 fordi metoden ikke tar hensyn til trend "
            "eller sesong."
        ),
    ),
    (
        "demo",
        "order",
        (
            "Med 10 % sikkerhetsmargin (1,4) og 5 på lager blir utregningen 10,77, og "
            "Prognose foreslår å bestille 11."
        ),
    ),
    (
        "stock_zero",
        "order",
        (
            "Med 10 % sikkerhetsmargin (1,0) og 0 på lager blir utregningen 11,00, og "
            "Prognose foreslår å bestille 11."
        ),
    ),
    (
        "steady_covered",
        "order_none",
        (
            "Med 10 % sikkerhetsmargin (1,0) og 100 på lager blir utregningen −89,00, og "
            "Prognose foreslår ikke å bestille noe."
        ),
    ),
    (
        "few_valid_weeks",
        "no_decision",
        (
            "Prognose foreslår ingen mengde for dette produktet. Du bestemmer bestillingen "
            "selv."
        ),
    ),
    ("demo", "weeks_of_cover", "Lageret dekker 0,3 uker."),
    (
        "no_sales_expected",
        "weeks_of_cover_none",
        (
            "Hvor mange uker lageret dekker, kan ikke regnes ut, fordi prognosen ikke venter "
            "noe salg."
        ),
    ),
    (
        "demo",
        "confidence",
        (
            "Tillitsmerket er middels fordi det er 2 utsolgte uker og 1 uvanlig uke de siste "
            "12 ukene."
        ),
    ),
    (
        "steady",
        "confidence",
        (
            "Tillitsmerket er høyt fordi produktet har minst 104 uker salgshistorikk, minst "
            "100 gyldige uker og ingen varsler."
        ),
    ),
    (
        "short_history",
        "confidence",
        (
            "Tillitsmerket er middels fordi produktet har kortere salgshistorikk enn 104 "
            "uker."
        ),
    ),
    (
        "level_shift",
        "confidence",
        "Tillitsmerket er middels fordi det er nytt nivå de siste 12 ukene.",
    ),
    (
        "eleven_valid_weeks",
        "confidence",
        "Tillitsmerket er lavt fordi produktet har færre enn 12 gyldige uker.",
    ),
    (
        "ninety_nine_valid_weeks",
        "confidence",
        "Tillitsmerket er middels fordi produktet har færre enn 100 gyldige uker.",
    ),
    (
        "few_valid_weeks",
        "confidence",
        (
            "Tillitsmerket er lavt fordi det ikke finnes noen prognose, siden produktet har "
            "færre enn 3 gyldige uker."
        ),
    ),
    (
        "few_calculation_weeks",
        "confidence",
        (
            "Tillitsmerket er lavt fordi det ikke finnes noen prognose, siden produktet har "
            "færre uker brukt i beregningen enn vinduet."
        ),
    ),
    (
        "old_data",
        "confidence_other",
        "Merket tar også hensyn til gamle data, 9 uker siden siste gyldige uke.",
    ),
    (
        "demo",
        "scenarios",
        (
            "Scenarioene viser 15,8 hvis salget blir 10 % høyere, og 12,9 hvis det blir "
            "10 % lavere."
        ),
    ),
]


def built(name):
    build, latest = BUILDERS[name]
    return build(), latest


@pytest.mark.parametrize(
    ("case", "key", "expected"),
    SNAPSHOTS,
    ids=[f"{case}-{key}" for case, key, _ in SNAPSHOTS],
)
def test_each_template_has_a_snapshot(case, key, expected):
    """FR-26: the sentence of each template, written from a result, is exactly this text."""
    result, latest = built(case)
    sentences = dict(explanation.explain(result, *latest))

    assert normal(sentences[key]) == normal(expected)


def test_every_template_has_a_snapshot():
    """FR-26: no template is left without a snapshot, and no snapshot names a template that
    does not exist."""
    assert {key for _, key, _ in SNAPSHOTS} == set(explanation.TEMPLATES)


def test_every_template_is_filled_from_named_placeholders():
    """AD-5: every template uses named placeholders, never a position or a literal digit,
    and every placeholder is a value that `explanation_values` makes for some product."""
    made = set()
    for name in BUILDERS:
        result, latest = built(name)
        made |= set(explanation.explanation_values(result, *latest))
    for key, template in explanation.TEMPLATES.items():
        assert not re.search(r"\d", template), key
        fields = [
            field for _, field, _, _ in string.Formatter().parse(template) if field
        ]
        assert all(field.isidentifier() for field in fields), key
        assert set(fields) <= made, key


def test_the_sentences_keep_their_order_when_every_part_is_there():
    """FR-26: stockout weeks, excluded unusual weeks, the unusual-week warning, old data, the
    note, the order, the cover, the label with its other reason and the scenarios, in this
    order; and without a forecast the same order for the parts that apply."""
    assert keys_of(built("crowded")[0]) == [
        "method_moving_average",
        "week_forecasts",
        "left_out_stockout",
        "left_out_unusual",
        "unusual_excluded",
        "old_data",
        "note_flat_weeks",
        "order",
        "weeks_of_cover",
        "confidence",
        "confidence_other",
        "scenarios",
    ]
    assert keys_of(built("few_calculation_weeks_old")[0]) == [
        "no_forecast",
        "left_out_stockout",
        "old_data_no_forecast",
        "no_decision",
        "confidence",
        "confidence_other",
    ]
    assert keys_of(built("unusual_excluded_no_forecast")[0]) == [
        "no_forecast",
        "left_out_unusual",
        "unusual",
        "no_decision",
        "confidence",
        "confidence_other",
    ]


def test_a_note_without_a_template_is_an_error_and_not_left_out():
    """AD-4: as the note texts do, a new note is a KeyError until it has its sentence."""
    result = dataclasses.replace(demo_result(), notes=("a_new_note",))

    with pytest.raises(KeyError):
        text_of(result)


def test_a_product_without_a_forecast_says_why_and_has_no_forecast_sentences():
    """FR-26, FR-27, AG-1: no method, week forecast, order, cover or scenario sentence, the
    reason for the missing forecast, the label and the sentence that the user decides."""
    for name in ("few_valid_weeks", "few_calculation_weeks", "no_sales_week"):
        result, latest = built(name)
        keys = [sentence.key for sentence in explanation.explain(result, *latest)]

        assert keys == ["no_forecast", "no_decision", "confidence"], name
        assert text_of(result, latest).startswith(
            "Det finnes ingen prognose for dette produktet."
        )


def test_the_text_leaves_out_sales_figures_and_the_weeks_of_the_calculation():
    """FR-27: the demo product sold 31 units in its unusual week 42, and weeks 43 to 45 are
    its calculation weeks; none of them is in the text."""
    text = text_of(demo_result())
    numbers = NUMBER.findall(text)

    assert "31" not in numbers
    assert not {"42", "43", "44", "45"} & set(numbers)


def test_the_year_stands_only_next_to_a_week_of_another_year():
    """FR-27: weeks of the latest data week's own year have no year, also week 1."""
    own_year = text_of(result_of(steady(60), stockouts=(59,)), (2026, 52))
    other_year = text_of(result_of(steady(60), stockouts=(1,)), (2026, 52))

    assert "Uke 51 er holdt utenfor" in own_year
    assert "uke 53, 1/2027 og 2/2027" in own_year
    assert "Uke 45/2025 er holdt utenfor" in other_year
    assert "/2026" not in own_year + other_year


def test_the_order_calculation_and_the_scenarios_stay_in_the_text():
    """FR-26, the teacher's I-3: the user can follow the order calculation by hand, so the
    text keeps the unrounded result, the weeks of cover and the scenarios, and a quantity
    of 0 and a stock of 0 read right."""
    result = demo_result()
    text = normal(text_of(result))

    for figure in (
        display.two_decimals(result.order_unrounded),
        display.one_decimal(result.safety_margin_amount),
        display.weeks_of_cover(result.weeks_of_cover),
        display.one_decimal(result.scenarios[0].optimistic),
        display.one_decimal(result.scenarios[0].pessimistic),
    ):
        assert figure in text
    assert "og 0 på lager blir utregningen 11,00" in normal(
        text_of(*built("stock_zero")[:1])
    )


def test_a_product_with_one_valid_week_reads_in_the_singular():
    """FR-26: «1 gyldig uke» and not «1 gyldige uker»."""
    result, latest = built("one_valid_week")

    assert "Produktet har 1 gyldig uke." in text_of(result, latest)


def allowed_numbers(result, latest):
    """The numbers FR-27 allows for a product, made from the result on its own: the
    settings, the calculated values as display strings, the week numbers and years of the
    horizon weeks and the weeks left out, the counts of the warnings and the reason, and the
    fixed numbers that the active texts name."""
    settings = result.settings
    allowed = {
        display.whole_number(settings.window),
        display.factor(float(settings.smoothing_factor)),
        display.whole_number(settings.scenario_percentage),
        display.whole_number(settings.safety_margin),
        display.whole_number(result.stock_on_hand),
        display.whole_number(len(result.calculation_weeks)),
        display.whole_number(len(result.valid_weeks)),
        display.whole_number(len(result.recent_stockout_weeks)),
        display.whole_number(len(result.recent_unusual_weeks)),
        display.whole_number(len(result.recent_level_shift_weeks)),
        display.whole_number(trust.RECENT_WEEKS),
    }
    if result.weeks_since_latest_valid is not None:
        allowed.add(display.whole_number(result.weeks_since_latest_valid))
    weeks = []
    if result.base_forecast is not None:
        allowed |= {
            display.one_decimal(result.base_forecast),
            display.one_decimal(result.safety_margin_amount),
            display.two_decimals(result.order_unrounded),
            display.suggested_quantity(result.suggested_order_quantity),
            display.weeks_of_cover(result.weeks_of_cover),
        }
        allowed |= {display.one_decimal(value) for value in result.week_forecasts}
        for scenario in result.scenarios:
            allowed |= {
                display.one_decimal(scenario.normal),
                display.one_decimal(scenario.optimistic),
                display.one_decimal(scenario.pessimistic),
            }
        weeks += horizon_weeks(*latest)
    left_out = [*result.stockout_weeks]
    if not settings.unusual_weeks_included:
        left_out += result.unusual_weeks
    weeks += [
        week_at_position(position, result.history_length, *latest)
        for position in left_out
    ]
    for year, week in weeks:
        allowed |= {str(year), str(week)}
    # The fixed numbers of the rules, when the product's warnings, notes or reason name them.
    active = " ".join(
        [
            *(warning.text for warning in trust_texts.warning_texts(result, *latest)),
            *trust_texts.note_texts(result),
            trust_texts.confidence_reason(result),
        ]
    )
    allowed |= set(NUMBER.findall(active)) & FIXED_NUMBERS
    # The text's numbers are read without a sign, so the minus sign is not part of one.
    return {number.removeprefix(display.MINUS_SIGN) for number in allowed}


def assert_only_allowed_numbers(result, latest, label):
    text = text_of(result, latest)
    allowed = allowed_numbers(result, latest)
    assert set(NUMBER.findall(text)) <= allowed, (label, text)


@pytest.mark.parametrize("name", sorted(BUILDERS))
def test_every_number_of_a_snapshot_case_is_allowed(name):
    """FR-27, SM-6: each number in the text is an allowed number for that product."""
    result, latest = built(name)

    assert_only_allowed_numbers(result, latest, name)


def reference_result(row, **changes):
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


# The examples that run without seasonal adjustment, which is FR-9 (Should).
PLAIN_CASES = sorted(
    name for name, row in CASES.items() if row["seasonal_adjustment"] == "off"
)


@pytest.mark.parametrize("case", PLAIN_CASES)
def test_every_number_of_a_reference_example_is_allowed(case):
    """FR-27, SM-6: the same check for every example of the reference spreadsheet that
    runs without seasonal adjustment, in both methods and with unusual weeks in and out."""
    row = CASES[case]
    for changes in (
        {},
        {"method": MOVING_AVERAGE, "unusual_weeks_included": False},
        {"method": EXPONENTIAL_SMOOTHING},
    ):
        try:
            result = reference_result(row, **changes)
        except ValueError:
            continue
        assert_only_allowed_numbers(result, LATEST, f"{case} {changes}")


def test_every_number_of_every_reference_product_is_allowed():
    """FR-27, SM-6: the products of the spreadsheet, as the seed files carry them."""
    for row in reader.products():
        result = core.forecast_product(
            [Week(w.units_sold, w.stockout) for w in row["sales"]],
            row["stock_on_hand"],
            ForecastSettings(),
        )
        assert_only_allowed_numbers(result, LATEST, row["product"])


@pytest.mark.parametrize("customer_number", ["1001", "1002"])
def test_every_number_of_every_seed_product_is_allowed(seeded, customer_number):
    """FR-27, SM-6: all 62 products of the two seed companies, loaded as the product
    screen loads them."""
    from web import company_data
    from web.models import Company

    company = Company.objects.get(customer_number=customer_number)
    data = company_data.load_company_data(company)

    assert data.results
    for number, result in data.results.items():
        assert_only_allowed_numbers(result, data.latest_week, number)
