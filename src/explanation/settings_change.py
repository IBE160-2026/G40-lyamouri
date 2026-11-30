"""The wording of the confirmation after a settings change (AD-4; FR-21, UX-DR37).

The sentence names each new setting and one line per affected value gives the old and the
new value: «Foreslått bestillingsmengde: 11 → 17». The numbers are written through
`forecasting/display.py` (AD-3) and the names of the settings are those of Innstillinger,
read from `explanation/settings_form.py`. Only the standard library, `forecasting/` and
`explanation/` are imported (AD-1).
"""

from typing import NamedTuple

from explanation import settings_form as form
from forecasting import display
from forecasting import settings_change as change

ONE_CHANGE = "Innstillingen er endret: {clauses}."
SEVERAL_CHANGES = "Innstillingene er endret: {clauses}."
NOTHING_CHANGED = "Ingen innstillinger er endret."
ARROW = "→"
UNCHANGED = "(uendret)"

# The names of the values, as the product screen calls them. The scenarios are week 1's:
# weeks 2 and 3 repeat week 1 until seasonal adjustment is built (FR-9, Epic 5).
VALUE_LABELS = {
    change.BASE_FORECAST: "Grunnprognose",
    change.OPTIMISTIC: "Optimistisk scenario, uke 1",
    change.PESSIMISTIC: "Pessimistisk scenario, uke 1",
    change.SUGGESTED_ORDER_QUANTITY: "Foreslått bestillingsmengde",
}
# Every value is a forecast with one decimal, except the order quantity.
_FORMATS = {
    change.BASE_FORECAST: display.one_decimal,
    change.OPTIMISTIC: display.one_decimal,
    change.PESSIMISTIC: display.one_decimal,
    change.SUGGESTED_ORDER_QUANTITY: display.whole_number,
}


class Confirmation(NamedTuple):
    """What the confirmation says: the sentence and one line per affected value."""

    sentence: str
    lines: tuple[str, ...]


def _method_clause(value):
    names = dict(form.METHOD_OPTIONS)
    return f"{form.METHOD_LABEL.lower()} er nå {names[value].lower()}"


def _unusual_clause(included):
    action = "tas nå med" if included else "holdes nå utenfor"
    return f"{form.UNUSUAL_LABEL.lower()} {action}"


def _clause(changed):
    """One new setting as a clause: «sikkerhetsmargin er nå 50 %»."""
    name, value = changed.name, changed.value
    if name == change.METHOD:
        return _method_clause(value)
    if name == change.UNUSUAL_WEEKS:
        return _unusual_clause(value)
    label = form.LABELS[name].lower()
    if name == change.WINDOW:
        return f"{label} er nå {display.whole_number(value)} uker"
    if name == change.SMOOTHING_FACTOR:
        return f"{label} er nå {display.factor(value)}"
    return f"{label} er nå {display.percent(value)}"


def _join(clauses):
    """«a», «a og b», «a, b og c»."""
    if len(clauses) == 1:
        return clauses[0]
    return f"{', '.join(clauses[:-1])} og {clauses[-1]}"


def sentence(changed):
    """The sentence of the confirmation for the changed settings, or the statement that
    nothing changed (a second save of the same values, NFR-10)."""
    if not changed:
        return NOTHING_CHANGED
    clauses = _join([_clause(setting) for setting in changed])
    template = ONE_CHANGE if len(changed) == 1 else SEVERAL_CHANGES
    return template.format(clauses=clauses)


def _line(value):
    """«Grunnprognose: 14,3 → 13,8», with «–» for a missing value and «(uendret)» when the
    two are the same as displayed."""
    write = _FORMATS[value.name]

    def shown(number):
        return display.MISSING if number is None else write(number)

    text = f"{VALUE_LABELS[value.name]}: {shown(value.before)} {ARROW} {shown(value.after)}"
    return f"{text} {UNCHANGED}" if value.unchanged else text


def confirmation(changed, values=()):
    """The confirmation of a change: the sentence and, for a page with a product, one line
    for each of its affected values (UX-DR37). From a page without a product `values` is
    empty and only the sentence is shown (AD-2)."""
    return Confirmation(sentence(changed), tuple(_line(value) for value in values))
