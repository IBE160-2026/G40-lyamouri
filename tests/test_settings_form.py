"""The parsing and validation of the number settings (Story 3.1).

FR-20, NFR-10, AD-9, AD-4. The ranges are read from `forecasting/settings.py`, as the form
reads them, so a changed range changes the tests with it. The texts are the Message
Catalogue's, written out.
"""

from decimal import Decimal

import pytest
from django.core.exceptions import ValidationError

from explanation import settings_form as texts
from forecasting import settings as defaults
from web.forms import MAX_NUMBER_LENGTH, clean_setting, parse_number

NBSP = " "
NUMBER_SETTINGS = (
    texts.WINDOW,
    texts.SMOOTHING_FACTOR,
    texts.SCENARIO_PERCENTAGE,
    texts.SAFETY_MARGIN,
)


def text_of(value, name):
    """A bound of a range as a user types it: with a decimal comma for the factor."""
    if name == texts.SMOOTHING_FACTOR:
        return str(value).replace(".", ",")
    return str(value)


def refusal(name, text):
    with pytest.raises(ValidationError) as caught:
        clean_setting(name, text)
    return caught.value.messages[0]


@pytest.mark.parametrize(
    ("text", "number"),
    [
        ("10", Decimal(10)),
        (" 10 ", Decimal(10)),
        (f"{NBSP}10{NBSP}", Decimal(10)),
        ("0,3", Decimal("0.3")),
        ("0.3", Decimal("0.3")),
        ("0,30", Decimal("0.30")),
        ("+5", Decimal(5)),
        ("-5", Decimal(-5)),
        ("10,0", Decimal(10)),
    ],
)
def test_a_decimal_comma_and_a_decimal_point_are_the_same_number(text, number):
    """NFR-10, AD-9: the number in a field, with a comma or a point, spaces around it ignored."""
    assert parse_number(text) == number


@pytest.mark.parametrize(
    "text",
    [
        "",
        "   ",
        "abc",
        "1e2",
        "1,2,3",
        "1.2.3",
        "1 000",
        ",5",
        "5,",
        "--5",
        "0x10",
        "٣",  # an Arabic-Indic digit is not an ASCII digit
        "１０",  # full-width digits
        "1\x00",
        "10\n20",
        "9" * (MAX_NUMBER_LENGTH + 1),
        # 29 to 32 digits once crashed the form: Decimal's remainder gives InvalidOperation
        # beyond its 28 digits (code review of Story 3.1).
        *("9" * length for length in range(29, 33)),
        "0,30000000000000000000000000001",
    ],
)
def test_what_is_not_a_number_is_not_parsed(text):
    """NFR-10: empty, non-numeric, malformed, non-ASCII and too long input is not a number."""
    assert parse_number(text) is None


@pytest.mark.parametrize("name", NUMBER_SETTINGS)
def test_the_ends_of_each_range_are_accepted(name):
    """FR-20, AD-9: the smallest and the largest allowed value, read from the core's ranges."""
    bounds = texts.RANGES[name]

    assert clean_setting(name, text_of(bounds.minimum, name)) == bounds.minimum
    assert clean_setting(name, text_of(bounds.maximum, name)) == bounds.maximum


@pytest.mark.parametrize("name", NUMBER_SETTINGS)
def test_a_value_just_outside_a_range_is_refused_with_the_catalogue_text(name):
    """FR-20, UX-DR40: one step below the smallest and one above the largest value give
    «[Label] må være mellom [a] og [b] …. Den forrige verdien er beholdt.»"""
    bounds = texts.RANGES[name]
    step = Decimal("0.1") if name == texts.SMOOTHING_FACTOR else 1

    below = text_of(bounds.minimum - step, name)
    above = text_of(bounds.maximum + step, name)

    for text in (below, above):
        assert refusal(name, text) == texts.out_of_range(name)


def test_the_range_texts_are_the_catalogues():
    """UX-DR40, FR-20: the four range texts as the Message Catalogue and UX-DR11 give them."""
    assert refusal(texts.SAFETY_MARGIN, "101") == (
        f"Sikkerhetsmargin må være mellom 0 og 100{NBSP}%. Den forrige verdien er beholdt."
    )
    assert refusal(texts.SCENARIO_PERCENTAGE, "51") == (
        f"Scenarioprosent må være mellom 0 og 50{NBSP}%. Den forrige verdien er beholdt."
    )
    assert refusal(texts.WINDOW, "13") == (
        "Vindu må være mellom 2 og 12 uker. Den forrige verdien er beholdt."
    )
    assert refusal(texts.SMOOTHING_FACTOR, "1,0") == (
        "Glattingsfaktor må være mellom 0,1 og 0,9. Den forrige verdien er beholdt."
    )


def test_a_negative_number_is_a_number_out_of_range():
    """NFR-10, FR-20: «-1» is a number, so it gets the range text, not «Skriv et tall»."""
    assert refusal(texts.SAFETY_MARGIN, "-1") == texts.out_of_range(texts.SAFETY_MARGIN)


@pytest.mark.parametrize("text", ["", "abc", "1e2", "1,2,3", "٣"])
@pytest.mark.parametrize("name", NUMBER_SETTINGS)
def test_input_that_is_not_a_number_gets_the_catalogue_text(name, text):
    """NFR-10, UX-DR40: «Skriv et tall, for eksempel 10 eller 0,3. Den forrige verdien er beholdt.»"""
    assert refusal(name, text) == (
        "Skriv et tall, for eksempel 10 eller 0,3. Den forrige verdien er beholdt."
    )


@pytest.mark.parametrize(
    ("name", "text", "number"),
    [
        (texts.SAFETY_MARGIN, "10,0", 10),
        (texts.SCENARIO_PERCENTAGE, "20.00", 20),
        (texts.WINDOW, "3,0", 3),
        (texts.SMOOTHING_FACTOR, "0,30", Decimal("0.3")),
        (texts.SMOOTHING_FACTOR, "0.50", Decimal("0.5")),
    ],
)
def test_extra_decimals_that_are_all_zero_count_as_that_number(name, text, number):
    """NFR-10, AD-9: 10,0 is 10 and 0,30 is 0,3."""
    value = clean_setting(name, text)

    assert value == number
    assert type(value) is (Decimal if name == texts.SMOOTHING_FACTOR else int)


@pytest.mark.parametrize(
    ("name", "text", "message"),
    [
        (
            texts.WINDOW,
            "3,5",
            "Vindu må være et helt antall uker, for eksempel 3. Den forrige verdien er beholdt.",
        ),
        (
            texts.SCENARIO_PERCENTAGE,
            "10,5",
            "Scenarioprosent må være et helt tall, for eksempel 10. Den forrige verdien er beholdt.",
        ),
        (
            texts.SAFETY_MARGIN,
            "10.01",
            "Sikkerhetsmargin må være et helt tall, for eksempel 10. Den forrige verdien er beholdt.",
        ),
        (
            texts.SMOOTHING_FACTOR,
            "0,35",
            "Glattingsfaktor kan ha én desimal, for eksempel 0,3. Den forrige verdien er beholdt.",
        ),
    ],
)
def test_a_decimal_the_setting_cannot_have_is_refused_with_an_example(
    name, text, message
):
    """NFR-10, AD-9 (Story 3.1, the texts the catalogue lacked): a non-zero decimal in a
    whole-number setting, or a non-zero second decimal in the factor."""
    assert refusal(name, text) == message


def test_a_decimal_is_refused_before_the_range_is_checked():
    """AD-9: «13,5» is refused for its decimal, not for its range, so the user is told
    about the first problem they can fix."""
    assert refusal(texts.WINDOW, "13,5") == texts.too_many_decimals(texts.WINDOW)


def test_the_form_reads_its_ranges_from_the_core(monkeypatch):
    """AD-9: the ranges the form checks are the ones in `forecasting/settings.py`; there
    is no second copy. A range changed there is the range checked here."""
    narrower = defaults.Range(default=3, minimum=3, maximum=4)
    monkeypatch.setitem(texts.RANGES, texts.WINDOW, narrower)

    assert clean_setting(texts.WINDOW, "4") == 4
    assert refusal(texts.WINDOW, "5") == texts.out_of_range(texts.WINDOW)
    assert texts.RANGES[texts.SAFETY_MARGIN] is defaults.SAFETY_MARGIN
    assert texts.RANGES[texts.SMOOTHING_FACTOR] is defaults.SMOOTHING_FACTOR


@pytest.mark.parametrize("name", NUMBER_SETTINGS)
@pytest.mark.parametrize("length", [MAX_NUMBER_LENGTH + 1, 28, 29, 32, 200])
def test_a_long_number_is_refused_and_never_crashes(name, length):
    """NFR-10 (code review of Story 3.1): a number longer than the limit, also at 29 to 32 digits
    where Decimal's remainder once raised InvalidOperation, is refused with the catalogue text
    «Skriv et tall …», not with an error page."""
    assert refusal(name, "9" * length) == texts.NOT_A_NUMBER


@pytest.mark.parametrize("name", NUMBER_SETTINGS)
def test_a_number_of_the_longest_allowed_length_is_checked_against_the_range(name):
    """NFR-10, AD-9: a number at the length limit is a number, so it gets the range text."""
    text = "0," + "0" * (MAX_NUMBER_LENGTH - 3) + "1"

    assert len(text) == MAX_NUMBER_LENGTH
    assert refusal(name, text) in (
        texts.too_many_decimals(name),
        texts.out_of_range(name),
    )
