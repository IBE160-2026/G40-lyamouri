"""The wording of the confirmation after a settings change (Story 3.2).

FR-21, AD-4, UX-DR37. The texts are the Message Catalogue's «Settings confirmation» row,
written out; the numbers of the lines come from the reference spreadsheet through the core.
"""

from decimal import Decimal

import pytest
from settings_variants import VARIANTS, case, core_weeks, settings_of

from explanation import settings_change as text
from forecasting import display
from forecasting import settings_change as change
from forecasting.forecast import forecast_product

NBSP = " "


def changed(name, value):
    return change.ChangedSetting(name, value)


def value(name, before, after, unchanged=False):
    return change.AffectedValue(name, before, after, unchanged)


@pytest.mark.parametrize(
    ("setting", "sentence"),
    [
        (
            changed(change.SAFETY_MARGIN, 50),
            f"Innstillingen er endret: sikkerhetsmargin er nå 50{NBSP}%.",
        ),
        (
            changed(change.SCENARIO_PERCENTAGE, 20),
            f"Innstillingen er endret: scenarioprosent er nå 20{NBSP}%.",
        ),
        (
            changed(change.WINDOW, 4),
            "Innstillingen er endret: vindu er nå 4 uker.",
        ),
        (
            changed(change.SMOOTHING_FACTOR, Decimal("0.5")),
            "Innstillingen er endret: glattingsfaktor er nå 0,5.",
        ),
        (
            changed(change.METHOD, "exponential_smoothing"),
            "Innstillingen er endret: prognosemetode er nå eksponentiell glatting.",
        ),
        (
            changed(change.METHOD, "moving_average"),
            "Innstillingen er endret: prognosemetode er nå glidende gjennomsnitt.",
        ),
        (
            changed(change.UNUSUAL_WEEKS, True),
            "Innstillingen er endret: uvanlige uker tas nå med.",
        ),
        (
            changed(change.UNUSUAL_WEEKS, False),
            "Innstillingen er endret: uvanlige uker holdes nå utenfor.",
        ),
    ],
)
def test_the_sentence_names_the_new_setting(setting, sentence):
    """FR-21, UX-DR37: «Innstillingen er endret: [sikkerhetsmargin] er nå [50] %.», with a
    no-break space before «%» (AD-3)."""
    assert text.sentence((setting,)) == sentence


def test_several_settings_are_named_in_one_sentence():
    """FR-21: two or more changes read «Innstillingene er endret: a og b» and «a, b og c»."""
    two = (changed(change.WINDOW, 4), changed(change.SAFETY_MARGIN, 50))
    three = two + (changed(change.UNUSUAL_WEEKS, False),)

    assert text.sentence(two) == (
        f"Innstillingene er endret: vindu er nå 4 uker og sikkerhetsmargin er nå 50{NBSP}%."
    )
    assert text.sentence(three) == (
        "Innstillingene er endret: vindu er nå 4 uker, "
        f"sikkerhetsmargin er nå 50{NBSP}% og uvanlige uker holdes nå utenfor."
    )


def test_no_change_says_so():
    """FR-21, NFR-10: a save that changes nothing is told, so that «Lagre» never ends in
    silence."""
    assert text.sentence(()) == "Ingen innstillinger er endret."
    assert text.confirmation(()) == ("Ingen innstillinger er endret.", ())


@pytest.mark.parametrize("variant", VARIANTS, ids=lambda variant: variant.name)
def test_each_line_writes_the_old_and_the_new_value_of_the_spreadsheet(variant):
    """FR-21, AD-17, UX-DR37: «Label: old → new», each written as the page shows it, from
    the values of the workbook's two cases."""
    before_row, after_row = case(variant.before), case(variant.after)
    before = forecast_product(
        core_weeks(before_row), before_row["stock_on_hand"], settings_of(before_row)
    )
    after = forecast_product(
        core_weeks(after_row), after_row["stock_on_hand"], settings_of(after_row)
    )
    result = change.describe_settings_change(before, after)

    confirmation = text.confirmation(result.changed, result.values)

    for line, (name, column) in zip(confirmation.lines, variant.values, strict=True):
        write = (
            display.whole_number
            if name == change.SUGGESTED_ORDER_QUANTITY
            else display.one_decimal
        )
        assert line == (
            f"{text.VALUE_LABELS[name]}: {write(before_row[column])} → "
            f"{write(after_row[column])}"
        )


def test_the_catalogue_examples():
    """FR-21, UX-DR37: «Foreslått bestillingsmengde: 11 → 17», «Grunnprognose: 14,3 → 14,3
    (uendret)» and «Grunnprognose: 14,3 → –», and the reverse."""
    lines = text.confirmation(
        (changed(change.WINDOW, 4),),
        (
            value(change.SUGGESTED_ORDER_QUANTITY, 11, 17),
            value(change.BASE_FORECAST, 14.333, 14.34, unchanged=True),
            value(change.BASE_FORECAST, 14.333, None),
            value(change.BASE_FORECAST, None, 14.333),
            value(change.OPTIMISTIC, None, None, unchanged=True),
        ),
    ).lines

    assert lines == (
        "Foreslått bestillingsmengde: 11 → 17",
        "Grunnprognose: 14,3 → 14,3 (uendret)",
        "Grunnprognose: 14,3 → –",
        "Grunnprognose: – → 14,3",
        "Optimistisk scenario, uke 1: – → – (uendret)",
    )


def test_from_a_page_without_a_product_only_the_sentence_is_written():
    """FR-21, AD-2: no product, no lines."""
    assert text.confirmation((changed(change.WINDOW, 4),)).lines == ()


def test_every_value_and_setting_has_a_text():
    """FR-21, AD-4: a new setting or value cannot be left without wording."""
    assert set(text.VALUE_LABELS) == set(change.VALUES)
    for setting in change.SETTINGS:
        value_of = {
            change.METHOD: "moving_average",
            change.UNUSUAL_WEEKS: True,
            change.SMOOTHING_FACTOR: Decimal("0.3"),
        }.get(setting, 10)
        assert text.sentence((changed(setting, value_of),))
