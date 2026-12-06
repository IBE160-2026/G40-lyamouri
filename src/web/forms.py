"""Forms (AD-10)."""

import re
from decimal import Decimal

from django import forms
from django.core.exceptions import ValidationError

from explanation import settings_form as texts
from forecasting import settings as defaults

# The length of Company.customer_number (a test keeps the two equal); forms.py reads no model
# (AD-7).
MAX_CUSTOMER_NUMBER_LENGTH = 20
MAX_PASSWORD_LENGTH = 1024


class LoginForm(forms.Form):
    """The customer number and password of Innlogging (FR-1).

    A blank field, a NUL character that the database cannot store, or a value longer
    than the limit is as wrong as a wrong password: the view shows one message for all
    of them. The limits keep a huge value from being looked up or hashed: 20 is the
    length of a customer number in the model, and 1024 is far above any real password.
    """

    customer_number = forms.CharField(max_length=MAX_CUSTOMER_NUMBER_LENGTH)
    password = forms.CharField(strip=False, max_length=MAX_PASSWORD_LENGTH)


# One sign, ASCII digits and one decimal comma or point. Everything else is not a number.
NUMBER = re.compile(r"[+-]?[0-9]+(?:[.,][0-9]+)?")
# A longer text cannot be a setting. The limit also keeps every number well inside the 28
# digits of Decimal's context, where the remainder of a longer number raises InvalidOperation
# instead of giving an answer (code review of Story 3.1).
MAX_NUMBER_LENGTH = 12


def parse_number(text):
    """The number in a field as a `Decimal`, or None when it is not a number (NFR-10, AD-9).

    A decimal comma and a decimal point both count: «0,3» and «0.3» are the same number.
    """
    text = text.strip()
    if len(text) > MAX_NUMBER_LENGTH or not NUMBER.fullmatch(text):
        return None
    return Decimal(text.replace(",", "."))


def clean_setting(name, text):
    """The value of one number setting from what the user typed, or a ValidationError
    with the Message Catalogue text (FR-20, NFR-10, AD-9).

    A value whose extra decimals are all zero counts as that number («10,0» is 10), and a
    value with another decimal than the setting has is refused before the range is checked.
    The window and both percentages are whole numbers; the smoothing factor has one decimal.
    """
    value = parse_number(text)
    if value is None:
        raise ValidationError(texts.NOT_A_NUMBER)
    bounds = texts.RANGES[name]
    if name == texts.SMOOTHING_FACTOR:
        if (value * 10) % 1 != 0:
            raise ValidationError(texts.too_many_decimals(name))
        result = Decimal(int(value * 10)) / 10
    else:
        if value % 1 != 0:
            raise ValidationError(texts.too_many_decimals(name))
        result = int(value)
    if not bounds.minimum <= result <= bounds.maximum:
        raise ValidationError(texts.out_of_range(name))
    return result


def clean_unusual_choice(value):
    """Whether the unusual weeks are included, from the choice a form sent, or a
    ValidationError for anything else. Innstillinger and the switch below the chart share
    it, so that both accept the same two choices and nothing else (FR-20, FR-21, AD-9)."""
    if value not in (texts.INCLUDED, texts.EXCLUDED):
        raise ValidationError(texts.UNKNOWN_CHOICE)
    return value == texts.INCLUDED


class UnusualWeeksForm(forms.Form):
    """The switch below the chart (FR-21, UX-DR25, AD-10).

    It sends the state it wants, `included` or `excluded`, and never «change»: a hidden field
    before the checkbox gives `excluded` when the box is clear, and the box gives `included`
    when it is checked, the last value of the name winning. A repeated submit therefore sets
    the same state (NFR-10). A missing or unknown choice is refused and saves nothing.
    """

    unusual_weeks = forms.Field(required=False)

    def clean_unusual_weeks(self):
        return clean_unusual_choice(self.cleaned_data["unusual_weeks"])


class SettingsForm(forms.Form):
    """Innstillinger (FR-20, FR-22, AD-9, AD-10).

    The fields are plain fields, so that the number settings are parsed here and not by
    Django's number fields, which refuse a decimal comma. A number field that the POST does
    not send, as a field disabled in the page is not, keeps its saved value: its cleaned value
    is None. A field that is sent is always checked, and if any is refused nothing is saved.
    The method and the unusual weeks are radio buttons that a browser always sends, so a
    missing or unknown choice is refused.
    """

    method = forms.Field(required=False)
    unusual_weeks = forms.Field(required=False)
    window = forms.Field(required=False)
    smoothing_factor = forms.Field(required=False)
    scenario_percentage = forms.Field(required=False)
    safety_margin = forms.Field(required=False)

    def clean_method(self):
        value = self.cleaned_data["method"]
        if value not in defaults.METHODS:
            raise ValidationError(texts.UNKNOWN_CHOICE)
        return value

    def clean_unusual_weeks(self):
        return clean_unusual_choice(self.cleaned_data["unusual_weeks"])

    def _clean_number(self, name):
        """The value of a number field, or None when it was not sent or its method is not
        the selected one: the window is not used with exponential smoothing, nor the factor
        with the moving average, so what a no-script user left in the other field is ignored,
        not refused above a greyed-out field, and the saved value stays (FR-20, D-4)."""
        value = self.cleaned_data[name]
        used_by = texts.USED_BY.get(name)
        selected = self.cleaned_data.get("method")
        if value is None or (
            used_by and selected in defaults.METHODS and used_by != selected
        ):
            return None
        return clean_setting(name, value)

    def clean_window(self):
        return self._clean_number(texts.WINDOW)

    def clean_smoothing_factor(self):
        return self._clean_number(texts.SMOOTHING_FACTOR)

    def clean_scenario_percentage(self):
        return self._clean_number(texts.SCENARIO_PERCENTAGE)

    def clean_safety_margin(self):
        return self._clean_number(texts.SAFETY_MARGIN)
