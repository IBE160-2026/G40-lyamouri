"""The template explanation «Forklaring» of the product screen (AD-4, AD-5; FR-26, FR-27, UX-DR31).

Each sentence is a template with named placeholders, such as `{base_forecast}`, which
`explanation_values` fills from the `ProductResult`. Every number is written through
`forecasting/display.py` (AD-3), the warnings, the note and the reason phrases come
from `explanation/trust.py` (AD-4), and no language model takes part (AG-1, AG-2). The text
leaves out sales figures and the week numbers of calculation weeks, and names a year only
next to a week left out, or a horizon week, that lies in another year than the latest data
week (FR-27). The same result always gives the same text. Only the standard library and
`forecasting/` and `explanation/` are imported (AD-1).
"""

from typing import NamedTuple

from explanation import decision
from explanation import trust as trust_texts
from explanation.worksheet import used_weeks
from forecasting import display, trust
from forecasting.forecast import (
    MINIMUM_VALID_WEEKS,
    TOO_FEW_CALCULATION_WEEKS,
    TOO_FEW_VALID_WEEKS,
)
from forecasting.horizon import horizon_weeks, week_at_position
from forecasting.settings import MOVING_AVERAGE

# The sentences of the explanation, one template each, in the order that FR-26 fixes.
# The example for Strøsand 25 kg in EXPERIENCE.md is these templates filled.
TEMPLATES = {
    "method_moving_average": (
        "Prognosen bruker glidende gjennomsnitt over de {used_weeks} siste ukene brukt "
        "i beregningen."
    ),
    "method_exponential_smoothing": (
        "Prognosen bruker eksponentiell glatting med faktor {smoothing_factor} over de "
        "{calculation_weeks} ukene brukt i beregningen."
    ),
    "week_forecasts": "Det gir {base_forecast} per uke for {horizon_weeks}.",
    "no_forecast": (
        "Det finnes ingen prognose for dette produktet. {insufficient_data_warning}"
    ),
    "left_out_stockout": "{stockout_weeks} er holdt utenfor fordi varen var utsolgt.",
    "left_out_unusual": (
        "{left_out_unusual_weeks} er holdt utenfor fordi salget var uvanlig høyt."
    ),
    "left_out_none": "Ingen uker er holdt utenfor beregningen.",
    "unusual_included": (
        "Det er {recent_unusual} de siste {recent_weeks} ukene, og uvanlige uker tas "
        "med i beregningen."
    ),
    "unusual_excluded": (
        "Det er {recent_unusual} de siste {recent_weeks} ukene, og uvanlige uker holdes "
        "utenfor beregningen."
    ),
    "unusual": "Det er {recent_unusual} de siste {recent_weeks} ukene.",
    "old_data": "{old_data_warning}",
    "old_data_no_forecast": (
        "Det har gått {weeks_since_valid} uker siden siste gyldige uke."
    ),
    "note_flat_weeks": "{flat_weeks_note}",
    "order": (
        "Med {safety_margin} sikkerhetsmargin ({safety_margin_amount}) og "
        "{stock_on_hand} på lager blir utregningen {order_unrounded}, og Prognose "
        "foreslår å bestille {suggested_order_quantity}."
    ),
    "order_none": (
        "Med {safety_margin} sikkerhetsmargin ({safety_margin_amount}) og "
        "{stock_on_hand} på lager blir utregningen {order_unrounded}, og Prognose "
        "foreslår ikke å bestille noe."
    ),
    "no_decision": "{decision_note}",
    "weeks_of_cover": "Lageret dekker {weeks_of_cover} uker.",
    "weeks_of_cover_none": (
        "Hvor mange uker lageret dekker, kan ikke regnes ut, fordi prognosen ikke "
        "venter noe salg."
    ),
    "confidence": "Tillitsmerket er {label} fordi {reason}.",
    "confidence_other": "Merket tar også hensyn til {other_reasons}.",
    "scenarios": (
        "Scenarioene viser {optimistic} hvis salget blir {scenario_percentage} høyere, "
        "og {pessimistic} hvis det blir {scenario_percentage} lavere."
    ),
}

# «Tillitsmerket er lavt», «middels», «høyt»: the label agrees with the neuter «merket».
LABEL_WORDS = {trust.LAV: "lavt", trust.MIDDELS: "middels", trust.HOY: "høyt"}
# What the reason of R-16 follows after «fordi», by the condition that decided the label.
REASON_LEADS = {
    trust.ACTIVE_WARNING: "det er ",
    trust.FEWER_THAN_12_VALID_WEEKS: "produktet har ",
    trust.SHORT_HISTORY: "produktet har ",
    trust.FEWER_THAN_100_VALID_WEEKS: "produktet har ",
    trust.ALL_CLEAR: "produktet har ",
}


# The note of FR-7 is the only one built; any other note is a KeyError, so a new note is never
# left out of the explanation silently (as in `trust_texts.note_texts`).
NOTE_KEYS = {trust.WEEKS_REPEAT_WEEK_1: "note_flat_weeks"}


class Sentence(NamedTuple):
    """One sentence of the explanation and the key of the template that wrote it."""

    key: str
    text: str


def _capital(text):
    return f"{text[0].upper()}{text[1:]}"


def _count(number, singular, plural):
    """«1 uvanlig uke» or «2 uvanlige uker»."""
    return f"{display.whole_number(number)} {singular if number == 1 else plural}"


def _unusual_left_out(result):
    """True when the setting leaves the unusual weeks out of the calculation and the
    product has some, with or without a forecast."""
    return bool(result.unusual_weeks) and not result.settings.unusual_weeks_included


def _weeks_phrase(result, positions, iso_year, iso_week):
    """«uke 38 og 39» for positions, the year only on a week of another year than the
    latest data week (FR-27)."""
    return display.week_list_marking_year(
        [
            week_at_position(position, result.history_length, iso_year, iso_week)
            for position in positions
        ],
        iso_year,
    )


def _reason(result):
    """The reason of R-16 as the words after «fordi», and the other active warnings."""
    condition, others = trust_texts.reason_phrases(result)
    if result.confidence_condition == TOO_FEW_VALID_WEEKS:
        minimum = display.whole_number(MINIMUM_VALID_WEEKS)
        reason = (
            f"det ikke finnes noen prognose, siden produktet har færre enn {minimum} "
            "gyldige uker"
        )
    elif result.confidence_condition == TOO_FEW_CALCULATION_WEEKS:
        reason = (
            "det ikke finnes noen prognose, siden produktet har færre uker brukt i "
            "beregningen enn vinduet"
        )
    else:
        reason = REASON_LEADS[result.confidence_condition] + condition
    return reason, trust_texts.and_list(others)


def explanation_values(result, iso_year, iso_week):
    """The values of the placeholders for a product whose company has its latest data week
    in the given ISO year and week; a placeholder that the product has no value for is
    left out. Every number is a display string made from the result (AD-3, AD-5). Without a
    sales week no ISO week is needed, because no week is named then."""
    values = {
        "recent_weeks": display.whole_number(trust.RECENT_WEEKS),
        "label": LABEL_WORDS[result.confidence_label],
    }
    values["reason"], other_reasons = _reason(result)
    if other_reasons:
        values["other_reasons"] = other_reasons
    warnings = {
        warning.code: warning.text
        for warning in trust_texts.warning_texts(result, iso_year, iso_week)
    }
    if trust.INSUFFICIENT_DATA in warnings:
        # «Forklaring» keeps its own sentence for too few valid weeks (SM-10 round 1 changed
        # the warning of the trust panel and the reason only).
        values["insufficient_data_warning"] = (
            trust_texts.explanation_insufficient_data_text(result)
        )
    if trust.OLD_DATA in warnings:
        values["old_data_warning"] = warnings[trust.OLD_DATA]
        values["weeks_since_valid"] = display.whole_number(
            result.weeks_since_latest_valid
        )
    if result.recent_unusual_weeks:
        values["recent_unusual"] = _count(
            len(result.recent_unusual_weeks), "uvanlig uke", "uvanlige uker"
        )
    if result.stockout_weeks:
        values["stockout_weeks"] = _capital(
            _weeks_phrase(result, result.stockout_weeks, iso_year, iso_week)
        )
    if _unusual_left_out(result):
        values["left_out_unusual_weeks"] = _capital(
            _weeks_phrase(result, result.unusual_weeks, iso_year, iso_week)
        )
    if result.base_forecast is None:
        values["decision_note"] = decision.NO_DECISION
        return values

    settings = result.settings
    used = used_weeks(result)
    values.update(
        {
            "used_weeks": display.whole_number(len(used)),
            "calculation_weeks": display.whole_number(len(result.calculation_weeks)),
            "smoothing_factor": display.factor(float(settings.smoothing_factor)),
            "base_forecast": display.one_decimal(result.base_forecast),
            "horizon_weeks": display.week_list_marking_year(
                horizon_weeks(iso_year, iso_week), iso_year
            ),
            "flat_weeks_note": trust_texts.FLAT_WEEKS_NOTE,
            "safety_margin": display.percent(settings.safety_margin),
            "safety_margin_amount": display.one_decimal(result.safety_margin_amount),
            "stock_on_hand": display.whole_number(result.stock_on_hand),
            "order_unrounded": display.two_decimals(result.order_unrounded),
            "suggested_order_quantity": display.suggested_quantity(
                result.suggested_order_quantity
            ),
            "scenario_percentage": display.percent(settings.scenario_percentage),
            "optimistic": display.one_decimal(result.scenarios[0].optimistic),
            "pessimistic": display.one_decimal(result.scenarios[0].pessimistic),
        }
    )
    if result.weeks_of_cover is not None:
        values["weeks_of_cover"] = display.weeks_of_cover(result.weeks_of_cover)
    return values


def _keys(result):
    """The keys of the templates that the product's explanation uses, in FR-26 order."""
    forecast = result.base_forecast is not None
    keys = []
    if forecast:
        method = (
            "method_moving_average"
            if result.settings.method == MOVING_AVERAGE
            else "method_exponential_smoothing"
        )
        keys += [method, "week_forecasts"]
    else:
        keys.append("no_forecast")
    if result.stockout_weeks:
        keys.append("left_out_stockout")
    unusual_out = _unusual_left_out(result)
    if unusual_out:
        keys.append("left_out_unusual")
    if forecast and not result.stockout_weeks and not unusual_out:
        keys.append("left_out_none")
    if result.recent_unusual_weeks:
        keys.append(
            "unusual"
            if not forecast
            else "unusual_excluded"
            if not result.settings.unusual_weeks_included
            else "unusual_included"
        )
    if trust.OLD_DATA in result.warnings:
        keys.append("old_data" if forecast else "old_data_no_forecast")
    keys.extend(NOTE_KEYS[note] for note in result.notes)
    if forecast:
        keys.append("order" if result.suggested_order_quantity else "order_none")
        keys.append(
            "weeks_of_cover"
            if result.weeks_of_cover is not None
            else "weeks_of_cover_none"
        )
    else:
        keys.append("no_decision")
    keys.append("confidence")
    if trust_texts.reason_phrases(result)[1]:
        keys.append("confidence_other")
    if forecast:
        keys.append("scenarios")
    return keys


def explain(result, iso_year, iso_week):
    """The sentences of the explanation of a product, in the order of FR-26, each with the
    key of its template. A product whose company has its latest data week in the given ISO
    year and week; without a sales week the ISO week is not used."""
    values = explanation_values(result, iso_year, iso_week)
    return tuple(
        Sentence(key, TEMPLATES[key].format(**values)) for key in _keys(result)
    )


def explanation_text(result, iso_year, iso_week):
    """The explanation as one text: the sentences with a space between them."""
    return " ".join(sentence.text for sentence in explain(result, iso_year, iso_week))
