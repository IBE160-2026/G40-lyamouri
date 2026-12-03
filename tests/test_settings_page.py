"""Innstillinger, the page for the company settings (Story 3.1).

FR-2, FR-20, FR-22, NFR-6, NFR-10, NFR-11, SM-5, AD-7, AD-9, AD-10, AD-11, D-4, UX-DR7,
UX-DR11, UX-DR15, UX-DR38. The texts are the Message Catalogue's, written out; the ranges
are the core's (`forecasting/settings.py`).
"""

import json
import os
import re
import shutil
import subprocess
from decimal import Decimal
from urllib.parse import quote

import pytest
from django.contrib.staticfiles import finders
from django.test import Client
from test_company_data import add_product

from explanation import settings_form as texts
from forecasting import settings as defaults
from web import queries
from web.models import Company, CompanySettings

NBSP = " "
SCOPE = "Endringen gjelder alle produkter i bedriften."
KEPT = "Den forrige verdien er beholdt."
NOT_A_NUMBER = f"Skriv et tall, for eksempel 10 eller 0,3. {KEPT}"
URL = "/innstillinger/"


def logged_in(company):
    client = Client()
    client.force_login(company)
    return client


def valid(**changes):
    """A complete form as a browser sends it for the saved defaults, with changes. A value
    of None leaves the field out, as a disabled field is left out."""
    data = {
        "method": defaults.MOVING_AVERAGE,
        "window": "3",
        "scenario_percentage": "10",
        "safety_margin": "10",
        "unusual_weeks": "included",
        "next": "/produkter/",
    }
    data.update(changes)
    return {name: value for name, value in data.items() if value is not None}


def saved(company):
    return CompanySettings.objects.get(company=company)


def field_of(html, name):
    """The input of a number field: its attributes as a dict, and the text of its value."""
    tag = re.search(rf'<input type="text"[^>]* name="{name}"[^>]*>', html)
    assert tag, name
    return tag[0], dict(re.findall(r'([\w-]+)="([^"]*)"', tag[0]))


def error_of(html, name):
    """The text of the refusal above a field, or None."""
    found = re.search(
        rf'<p class="error-message" id="{name}-error" role="alert">'
        rf'<span class="error-icon" aria-hidden="true">!</span>([^<]*)</p>',
        html,
    )
    return found[1] if found else None


@pytest.fixture
def company(two_companies):
    return two_companies[0].company


@pytest.fixture
def other(two_companies):
    return two_companies[1].company


def test_the_page_needs_a_login(client):
    """AD-6, FR-1: Innstillinger is for a logged-in company only; a visitor goes to the login."""
    for method in (client.get, client.post):
        response = method(URL)

        assert response.status_code == 302
        assert response["Location"] == "/"


def test_the_page_opens_on_its_own_and_starts_with_the_scope_note(company):
    """UX-DR11, FR-21: a page of its own, not a modal, whose first sentence is «Endringen
    gjelder alle produkter i bedriften.», and and the title «Innstillinger»."""
    response = logged_in(company).get(URL)
    html = response.content.decode()

    assert response.status_code == 200
    assert "<title>Innstillinger – Prognose</title>" in html
    assert re.search(
        rf'<h1>Innstillinger</h1>\s*<p class="settings-scope">{SCOPE}</p>', html
    )
    assert "<dialog" not in html and "aria-modal" not in html


def test_every_setting_has_a_visible_label_and_the_default_value(company):
    """FR-20, UX-DR11, NFR-11 (a company with no settings row): one field per setting,
    each with a visible label, the FR-20 defaults and the allowed values."""
    html = logged_in(company).get(URL).content.decode()

    assert re.search(r"<legend>Prognosemetode</legend>", html)
    assert re.search(r"<legend>Uvanlige uker</legend>", html)
    for name, label, value in (
        ("window", "Vindu", "3"),
        ("smoothing_factor", "Glattingsfaktor", "0,3"),
        ("scenario_percentage", "Scenarioprosent", "10"),
        ("safety_margin", "Sikkerhetsmargin", "10"),
    ):
        assert f'<label for="id_{name}">{label}</label>' in html
        _, attributes = field_of(html, name)
        assert attributes["id"] == f"id_{name}"
        assert attributes["value"] == value
        assert attributes["inputmode"] == "decimal"
    assert re.search(
        r'<input type="radio" name="method" value="moving_average"[^>]* checked>Glidende gjennomsnitt',
        html,
    )
    assert re.search(
        r'<input type="radio" name="method" value="exponential_smoothing"[^>]*>Eksponentiell glatting',
        html,
    )
    assert re.search(
        r'<input type="radio" name="unusual_weeks" value="included" checked>Tas med',
        html,
    )
    assert re.search(
        r'<input type="radio" name="unusual_weeks" value="excluded">Holdes utenfor',
        html,
    )
    for name, units in (
        ("window", "uker"),
        ("scenario_percentage", "%"),
        ("safety_margin", "%"),
    ):
        assert re.search(
            rf'id="id_{name}".*?<span class="unit">{re.escape(units)}</span>',
            html,
            re.DOTALL,
        )
    assert "2–12 uker" in html and "0,1–0,9" in html
    assert f"0–50{NBSP}%" in html and f"0–100{NBSP}%" in html
    assert "Sesongjustering" not in html


def test_the_page_shows_the_companys_saved_values(company):
    """FR-20, FR-22: the fields hold what the company saved, with a decimal comma."""
    CompanySettings.objects.create(
        company=company,
        method=defaults.EXPONENTIAL_SMOOTHING,
        window=7,
        smoothing_factor=Decimal("0.6"),
        scenario_percentage=25,
        safety_margin=40,
        unusual_weeks_included=False,
    )

    html = logged_in(company).get(URL).content.decode()

    assert field_of(html, "window")[1]["value"] == "7"
    assert field_of(html, "smoothing_factor")[1]["value"] == "0,6"
    assert field_of(html, "scenario_percentage")[1]["value"] == "25"
    assert field_of(html, "safety_margin")[1]["value"] == "40"
    assert re.search(r'value="exponential_smoothing"[^>]* checked>', html)
    assert re.search(r'value="excluded" checked>', html)


def test_the_setting_the_saved_method_does_not_use_is_disabled_and_keeps_its_value(
    company,
):
    """FR-20, UX-DR11: under the moving average the smoothing factor is disabled and shown
    as not in use, and the window is enabled; under exponential smoothing it is the other way
    round, and a disabled field still holds its saved value."""
    page = logged_in(company)
    CompanySettings.objects.create(
        company=company, window=8, smoothing_factor=Decimal("0.7")
    )

    moving = page.get(URL).content.decode()

    tag, _ = field_of(moving, "window")
    assert " disabled" not in tag
    tag, attributes = field_of(moving, "smoothing_factor")
    assert " disabled" in tag and attributes["value"] == "0,7"
    assert "smoothing_factor-unused" in attributes["aria-describedby"]
    assert re.search(
        r'<p class="field-hint field-unused" id="smoothing_factor-unused">Ikke i bruk med glidende gjennomsnitt\.</p>',
        moving,
    )
    assert re.search(
        r'<p class="field-hint field-unused" id="window-unused" hidden>Ikke i bruk med eksponentiell glatting\.</p>',
        moving,
    )

    CompanySettings.objects.filter(company=company).update(
        method=defaults.EXPONENTIAL_SMOOTHING
    )
    exponential = page.get(URL).content.decode()

    tag, attributes = field_of(exponential, "window")
    assert " disabled" in tag and attributes["value"] == "8"
    assert "window-unused" in attributes["aria-describedby"]
    assert re.search(
        r'<p class="field-hint field-unused" id="window-unused">Ikke i bruk med eksponentiell glatting\.</p>',
        exponential,
    )
    tag, _ = field_of(exponential, "smoothing_factor")
    assert " disabled" not in tag


def test_a_valid_form_is_saved_for_the_company_and_redirects_back(company):
    """FR-20, FR-22, AD-10: «Lagre» saves every value with a POST and redirects to the page
    the user came from, and the settings bar of that page shows the new values."""
    data = valid(
        window="6",
        scenario_percentage="20",
        safety_margin="50",
        unusual_weeks="excluded",
        next="/produkter/10001/",
    )
    client = logged_in(company)

    response = client.post(URL, data)

    assert response.status_code == 302
    assert response["Location"] == "/produkter/10001/"
    row = saved(company)
    assert (row.method, row.window, row.scenario_percentage, row.safety_margin) == (
        defaults.MOVING_AVERAGE,
        6,
        20,
        50,
    )
    assert row.unusual_weeks_included is False
    bar = client.get("/produkter/").content.decode()
    assert "Glidende gjennomsnitt, 6 uker" in bar
    assert f"Scenarioprosent 20{NBSP}%" in bar
    assert f"Sikkerhetsmargin 50{NBSP}%" in bar
    assert "Uvanlige uker: holdes utenfor" in bar


@pytest.mark.parametrize("text", ["0,3", "0.3", "0,30", " 0,3 "])
def test_a_decimal_comma_or_point_saves_the_same_factor(company, text):
    """NFR-10, AD-9: 0,3, 0.3 and 0,30 are the same factor, and the decimal comma is how
    it is shown again."""
    client = logged_in(company)
    data = valid(
        method=defaults.EXPONENTIAL_SMOOTHING, window=None, smoothing_factor=text
    )

    client.post(URL, data)

    assert saved(company).smoothing_factor == Decimal("0.3")
    assert (
        field_of(client.get(URL).content.decode(), "smoothing_factor")[1]["value"]
        == "0,3"
    )


def test_extra_zero_decimals_count_as_the_number(company):
    """NFR-10, AD-9: 10,0 is 10, and a window of 4,0 is 4."""
    logged_in(company).post(
        URL, valid(window="4,0", safety_margin="10,0", scenario_percentage="5.0")
    )

    row = saved(company)
    assert (row.window, row.safety_margin, row.scenario_percentage) == (4, 10, 5)


@pytest.mark.parametrize(
    "name", ["window", "smoothing_factor", "scenario_percentage", "safety_margin"]
)
def test_the_ends_of_every_range_are_saved(company, name):
    """FR-20, AD-9: the smallest and the largest allowed value of each number setting
    (read from the core's ranges) are accepted and saved."""
    bounds = texts.RANGES[name]
    method = (
        defaults.EXPONENTIAL_SMOOTHING
        if name == "smoothing_factor"
        else defaults.MOVING_AVERAGE
    )
    for value in (bounds.minimum, bounds.maximum):
        text = str(value).replace(".", ",")
        data = valid(method=method, **{name: text})
        if name == "smoothing_factor":
            data.pop("window")

        logged_in(company).post(URL, data)

        assert getattr(saved(company), name) == value


def test_the_method_and_its_setting_are_saved_in_one_post(company):
    """FR-20, AD-11, D-4: choosing exponential smoothing and sending the factor, with the
    window not sent as a disabled field is not, saves both, and the window keeps its value."""
    CompanySettings.objects.create(company=company, window=9)

    logged_in(company).post(
        URL,
        valid(
            method=defaults.EXPONENTIAL_SMOOTHING, window=None, smoothing_factor="0,5"
        ),
    )

    row = saved(company)
    assert row.method == defaults.EXPONENTIAL_SMOOTHING
    assert row.smoothing_factor == Decimal("0.5")
    assert row.window == 9


def test_a_field_the_post_does_not_send_keeps_its_saved_value(company):
    """FR-20, FR-22: without the script a field disabled for the saved method is not sent;
    a save that changes the method alone leaves it as it was, to be changed in a second save."""
    CompanySettings.objects.create(company=company, smoothing_factor=Decimal("0.8"))

    logged_in(company).post(
        URL, valid(method=defaults.EXPONENTIAL_SMOOTHING, window=None)
    )

    row = saved(company)
    assert row.method == defaults.EXPONENTIAL_SMOOTHING
    assert row.smoothing_factor == Decimal("0.8")


def test_saving_does_not_touch_the_seasonal_adjustment(company):
    """FR-9 is built in Epic 5: Innstillinger has no such field, and a save never turns it on or off."""
    CompanySettings.objects.create(company=company, seasonal_adjustment=True)

    logged_in(company).post(URL, valid(safety_margin="30"))

    assert saved(company).seasonal_adjustment is True


@pytest.mark.parametrize(
    ("name", "text", "message"),
    [
        (
            "safety_margin",
            "101",
            f"Sikkerhetsmargin må være mellom 0 og 100{NBSP}%. {KEPT}",
        ),
        (
            "safety_margin",
            "-1",
            f"Sikkerhetsmargin må være mellom 0 og 100{NBSP}%. {KEPT}",
        ),
        (
            "scenario_percentage",
            "51",
            f"Scenarioprosent må være mellom 0 og 50{NBSP}%. {KEPT}",
        ),
        ("window", "1", f"Vindu må være mellom 2 og 12 uker. {KEPT}"),
        ("window", "13", f"Vindu må være mellom 2 og 12 uker. {KEPT}"),
        (
            "smoothing_factor",
            "0,0",
            f"Glattingsfaktor må være mellom 0,1 og 0,9. {KEPT}",
        ),
        (
            "smoothing_factor",
            "1,0",
            f"Glattingsfaktor må være mellom 0,1 og 0,9. {KEPT}",
        ),
        ("safety_margin", "", NOT_A_NUMBER),
        ("window", "abc", NOT_A_NUMBER),
        ("safety_margin", "1e2", NOT_A_NUMBER),
        ("scenario_percentage", "1,2,3", NOT_A_NUMBER),
        ("window", "1\x00", NOT_A_NUMBER),
        ("safety_margin", "9" * 200, NOT_A_NUMBER),
        ("window", "3,5", f"Vindu må være et helt antall uker, for eksempel 3. {KEPT}"),
        (
            "safety_margin",
            "10,5",
            f"Sikkerhetsmargin må være et helt tall, for eksempel 10. {KEPT}",
        ),
        (
            "smoothing_factor",
            "0,35",
            f"Glattingsfaktor kan ha én desimal, for eksempel 0,3. {KEPT}",
        ),
    ],
)
def test_a_refused_value_saves_nothing_and_is_shown_above_its_field(
    company, name, text, message
):
    """FR-20, NFR-10, UX-DR38: a value outside its range, an empty or non-numeric value or a
    wrong decimal is refused with its Message Catalogue text above its field, with
    role="alert" and linked to it with aria-describedby; the previous value stays, and what
    was typed is shown again."""
    CompanySettings.objects.create(
        company=company,
        window=5,
        smoothing_factor=Decimal("0.4"),
        scenario_percentage=15,
        safety_margin=25,
    )
    before = {
        f: getattr(saved(company), f)
        for f in (
            "window",
            "smoothing_factor",
            "scenario_percentage",
            "safety_margin",
            "method",
        )
    }
    method = (
        defaults.EXPONENTIAL_SMOOTHING
        if name == "smoothing_factor"
        else defaults.MOVING_AVERAGE
    )
    data = valid(
        method=method,
        window="5" if name != "smoothing_factor" else None,
        smoothing_factor="0,4" if name != "smoothing_factor" else None,
        scenario_percentage="15",
        safety_margin="25",
    )
    data[name] = text

    response = logged_in(company).post(URL, data)

    assert response.status_code == 200
    html = response.content.decode()
    assert error_of(html, name) == message
    tag, attributes = field_of(html, name)
    assert 'aria-invalid="true"' in tag
    assert f"{name}-error" in attributes["aria-describedby"].split()
    assert {f: getattr(saved(company), f) for f in before} == before


def test_one_refused_field_saves_no_other_field_either(company):
    """FR-20, NFR-10: the form is saved whole or not at all, so a valid change next to a
    refused one is not applied, and both are shown again with what was typed."""
    CompanySettings.objects.create(company=company)

    response = logged_in(company).post(URL, valid(window="6", safety_margin="500"))

    html = response.content.decode()
    assert saved(company).window == defaults.WINDOW.default
    assert saved(company).safety_margin == defaults.SAFETY_MARGIN.default
    assert field_of(html, "window")[1]["value"] == "6"
    assert field_of(html, "safety_margin")[1]["value"] == "500"
    assert error_of(html, "window") is None
    assert error_of(html, "safety_margin")


def test_every_refusal_is_shown_when_several_fields_are_wrong(company):
    """UX-DR38: each wrong field has its own refusal."""
    response = logged_in(company).post(
        URL, valid(window="99", scenario_percentage="x", safety_margin="-4")
    )

    html = response.content.decode()
    assert error_of(html, "window")
    assert error_of(html, "scenario_percentage") == NOT_A_NUMBER
    assert error_of(html, "safety_margin")


@pytest.mark.parametrize("field", ["method", "unusual_weeks"])
@pytest.mark.parametrize("value", ["other", "", None])
def test_an_unknown_or_missing_choice_saves_nothing(company, field, value):
    """NFR-10: a radio button that is missing or holds another value (not what a browser
    sends) is refused above its group, and nothing is saved."""
    data = valid()
    data[field] = value
    data = {name: v for name, v in data.items() if v is not None}

    response = logged_in(company).post(URL, data)

    html = response.content.decode()
    assert response.status_code == 200
    assert (
        f'id="{"method" if field == "method" else "unusual_weeks"}-error" role="alert"'
        in html
    )
    assert f"Velg ett av alternativene. {KEPT}" in html
    assert not CompanySettings.objects.filter(company=company).exists()


def test_a_refused_form_keeps_the_typed_method_and_enables_the_field_it_uses(company):
    """D-4, NFR-10: after a refusal elsewhere, the form shows the method the user chose,
    with the setting that method uses enabled and the other one disabled."""
    data = valid(
        method=defaults.EXPONENTIAL_SMOOTHING,
        window=None,
        smoothing_factor="0,5",
        safety_margin="500",
    )

    html = logged_in(company).post(URL, data).content.decode()

    assert re.search(r'value="exponential_smoothing"[^>]* checked>', html)
    assert " disabled" not in field_of(html, "smoothing_factor")[0]
    assert " disabled" in field_of(html, "window")[0]
    assert field_of(html, "smoothing_factor")[1]["value"] == "0,5"
    assert field_of(html, "window")[1]["value"] == "3"


@pytest.mark.parametrize(
    ("raw", "expected"),
    [
        ("/produkter/10001/", "/produkter/10001/"),
        ("/produkter/", "/produkter/"),
        ("/produkter/?sok=hammer", "/produkter/?sok=hammer"),
        ("https://x.example/", "/produkter/"),
        ("http://x.example/produkter/", "/produkter/"),
        ("//x.example/produkter/", "/produkter/"),
        ("/\\x.example", "/produkter/"),
        ("javascript:alert(1)", "/produkter/"),
        ("produkter/10001/", "/produkter/"),
        ("/innstillinger/", "/produkter/"),
        ("/logg-ut/", "/produkter/"),
        ("/finnes-ikke/", "/produkter/"),
        ("/produkter/10001/\r\nSet-Cookie: x=1", "/produkter/"),
        ("http://[", "/produkter/"),
        ("http://a\u2100b/", "/produkter/"),
        ("/produkter/10001/#top", "/produkter/10001/"),
        ("/produkter/?sok=h#x", "/produkter/?sok=h"),
        ("/produkter/" + "a" * 3000, "/produkter/"),
        ("", "/produkter/"),
    ],
)
def test_a_saved_form_goes_back_only_to_a_page_in_the_app(company, raw, expected):
    """AD-10: the redirect after «Lagre» follows a path inside the app that leads to the
    product overview or a product, and any other address, including one outside the app,
    is ignored: the product overview opens instead."""
    data = valid()
    data["next"] = raw

    response = logged_in(company).post(URL, data)

    assert response.status_code == 302
    assert response["Location"] == expected


def test_the_missing_next_goes_to_the_product_overview(company):
    """AD-10: a form without a way back opens the product overview."""
    data = valid()
    del data["next"]

    assert logged_in(company).post(URL, data)["Location"] == "/produkter/"


def test_the_button_in_the_bar_carries_the_page_and_the_form_returns_there(company):
    """UX-DR11, UX-DR15, AD-10: «Endre innstillinger» opens the page with `fra` set to the
    page it was pressed on, and the form carries it on to «Lagre» (hidden) and «Avbryt» (the
    link), which returns without a change."""
    html = (
        logged_in(company)
        .get("/innstillinger/?fra=%2Fprodukter%2F10002%2F")
        .content.decode()
    )

    assert '<input type="hidden" name="next" value="/produkter/10002/">' in html
    assert re.search(
        r'<a class="button-secondary" href="/produkter/10002/">Avbryt</a>', html
    )
    assert 'class="button-primary">Lagre</button>' in html
    assert "Endre innstillinger" not in html


def test_an_address_outside_the_app_in_fra_is_not_followed_by_avbryt(company):
    """AD-10: `fra` is checked like `next`: an outside address gives the product overview."""
    html = logged_in(company).get(f"{URL}?fra=https://evil.example/").content.decode()

    assert "evil.example" not in html
    assert '<input type="hidden" name="next" value="/produkter/">' in html
    assert re.search(r'<a class="button-secondary" href="/produkter/">Avbryt</a>', html)


def test_avbryt_changes_nothing(company):
    """FR-20: «Avbryt» is a link, so opening the page and following it saves nothing."""
    client = logged_in(company)
    html = client.get(f"{URL}?fra=%2Fprodukter%2F10001%2F").content.decode()
    href = re.search(r'<a class="button-secondary" href="([^"]+)">Avbryt', html)[1]

    response = client.get(href)

    assert response.status_code == 200
    assert not CompanySettings.objects.filter(company=company).exists()


def test_the_same_form_twice_gives_the_same_result_without_an_error(company):
    """NFR-10, AD-10: submitting twice, as a reload of the redirect or the back button does,
    gives the same settings and the same redirect, and reloading the page shows them."""
    client = logged_in(company)
    data = valid(window="7", safety_margin="35")

    first, second = client.post(URL, data), client.post(URL, data)

    assert first.status_code == second.status_code == 302
    assert first["Location"] == second["Location"]
    assert CompanySettings.objects.filter(company=company).count() == 1
    assert saved(company).window == 7 and saved(company).safety_margin == 35
    assert client.get(URL).status_code == client.get(URL).status_code == 200


def test_a_form_without_the_token_is_refused(company):
    """AD-10: every change is a POST with CSRF protection."""
    client = Client(enforce_csrf_checks=True)
    client.force_login(company)

    response = client.post(URL, valid(safety_margin="77"))

    assert response.status_code == 403
    assert not CompanySettings.objects.filter(company=company).exists()


def test_the_page_takes_only_get_head_and_post(company):
    """NFR-10: another method gets «405», never a page or a change."""
    client = logged_in(company)

    assert client.head(URL).status_code == 200
    assert client.put(URL, valid()).status_code == 405
    assert client.delete(URL).status_code == 405


def test_the_page_is_not_kept_by_the_browser(company):
    """FR-2, NFR-10: like every page with company data, the settings page says that no cache
    may keep it, so Back after «Logg ut» asks the server."""
    response = logged_in(company).get(URL)

    assert "no-store" in response["Cache-Control"]
    assert "private" in response["Cache-Control"]


def test_the_settings_are_the_same_after_logging_out_and_in_again(two_companies):
    """FR-22, SM-5: saved settings survive a logout and a new login."""
    account = two_companies[0]
    client = Client()
    client.post("/", {"customer_number": "1001", "password": account.password})
    client.post(URL, valid(window="11", safety_margin="45", unusual_weeks="excluded"))

    client.post("/logg-ut/")
    assert client.get(URL)["Location"] == "/"
    client.post("/", {"customer_number": "1001", "password": account.password})
    html = client.get(URL).content.decode()

    assert field_of(html, "window")[1]["value"] == "11"
    assert field_of(html, "safety_margin")[1]["value"] == "45"
    assert re.search(r'value="excluded" checked>', html)


def test_a_saved_change_changes_what_every_page_calculates(company):
    """FR-20, FR-21, SM-3 (the effect, which Story 3.2 confirms with the old and the new
    value): a larger safety margin gives a larger suggested order quantity for a product
    with no stock, on the product screen, with no value kept from before."""
    add_product(company, "10009", (10,) * 13, stock=0)
    client = logged_in(company)

    def quantity():
        html = client.get("/produkter/10009/").content.decode()
        return int(re.search(r'<b class="quantity[^"]*">(\d+)</b>', html)[1])

    before = quantity()
    client.post(URL, valid(safety_margin="50"))
    after = quantity()
    client.post(URL, valid(safety_margin="10"))

    assert after > before
    assert quantity() == before


def test_the_script_hooks_are_on_the_page(company):
    """AD-11, D-4: what app.js looks for on Innstillinger is on the real page: the form, the
    method choices and the fields with the method that uses them, each with its note."""
    html = logged_in(company).get(URL).content.decode()

    assert "data-settings-form" in html
    assert html.count("data-method-choice") == 2
    assert 'data-used-by="moving_average"' in html
    assert 'data-used-by="exponential_smoothing"' in html


# Company A and company B each have their own row, and only A's page and POST touch A's.


def test_a_company_reads_and_changes_only_its_own_settings(two_companies):
    """FR-2, AD-7, SM-4: A's page shows A's values and never B's, A's POST changes only A's
    row, and the page has no way to name another company."""
    a, b = two_companies[0].company, two_companies[1].company
    CompanySettings.objects.create(company=a, window=4, safety_margin=33)
    CompanySettings.objects.create(
        company=b, window=9, safety_margin=77, scenario_percentage=44
    )

    a_html = logged_in(a).get(URL).content.decode()
    b_html = logged_in(b).get(URL).content.decode()

    assert field_of(a_html, "window")[1]["value"] == "4"
    assert field_of(b_html, "window")[1]["value"] == "9"
    # The values are compared as the fields hold them, not as substrings of the page: the page
    # holds a random CSRF token and a file time, which can contain «77» or «33» by chance.
    for name in ("window", "scenario_percentage", "safety_margin"):
        assert field_of(a_html, name)[1]["value"] != field_of(b_html, name)[1]["value"]
    assert field_of(a_html, "safety_margin")[1]["value"] == "33"
    assert field_of(b_html, "safety_margin")[1]["value"] == "77"
    assert field_of(b_html, "scenario_percentage")[1]["value"] == "44"
    assert "Testbedrift B" not in a_html and "Testbedrift A" not in b_html
    assert "company" not in re.findall(r'name="([^"]+)"', a_html)

    logged_in(a).post(URL, valid(window="6", safety_margin="12", company=str(b.pk)))

    assert (saved(a).window, saved(a).safety_margin) == (6, 12)
    row = saved(b)
    assert (row.window, row.safety_margin, row.scenario_percentage) == (9, 77, 44)


def test_a_company_without_a_row_gets_one_when_it_saves(company):
    """FR-20, FR-22: a company that has no settings row yet is saved with the values sent and
    the FR-20 defaults for the rest."""
    assert not CompanySettings.objects.filter(company=company).exists()

    queries.save_settings(
        company,
        method=defaults.MOVING_AVERAGE,
        unusual_weeks_included=True,
        window=5,
        smoothing_factor=None,
        scenario_percentage=None,
        safety_margin=None,
    )

    row = saved(company)
    assert row.window == 5
    assert row.smoothing_factor == defaults.SMOOTHING_FACTOR.default
    assert row.safety_margin == defaults.SAFETY_MARGIN.default


# Runs the real app.js against a small fake form: two method choices, the window (used by the
# moving average) and the smoothing factor (used by exponential smoothing), each with a note.
SETTINGS_DRIVER = """
const vm = require("vm");
const fs = require("fs");
const source = fs.readFileSync(process.argv[1], "utf8");

const LABELS = {
  window: { label: "Vindu", hint: "2–12 uker", note: "Ikke i bruk med eksponentiell glatting." },
  smoothing_factor: { label: "Glattingsfaktor", hint: "0,1–0,9", note: "Ikke i bruk med glidende gjennomsnitt." },
};

function build(options) {
  const listeners = {};
  const choice = (value, checked) => ({
    value,
    checked,
    addEventListener: (name, fn) => { listeners[value + ":" + name] = fn; },
  });
  const choices = [choice("moving_average", options.method === "moving_average"),
                   choice("exponential_smoothing", options.method === "exponential_smoothing")];
  const field = (usedBy, name) => {
    const input = { disabled: usedBy !== options.method, dataset: { describedby: name + "-range" }, attributes: {},
      setAttribute(attribute, value) { this.attributes[attribute] = value; } };
    const note = { hidden: usedBy === options.method, id: name + "-unused", textContent: LABELS[name].note };
    const label = { textContent: LABELS[name].label };
    const hint = { textContent: LABELS[name].hint };
    return { dataset: { usedBy }, input, note,
      querySelector: (selector) =>
        ({ "input": input, "label": label, ".field-unused": note,
           ".field-hint:not(.field-unused)": hint })[selector] || null };
  };
  const fields = [field("moving_average", "window"), field("exponential_smoothing", "smoothing_factor")];
  const status = { textContent: "", writes: 0 };
  const form = {
    querySelectorAll: (selector) =>
      selector === "[data-method-choice]" ? choices : selector === "[data-used-by]" ? fields : [],
    querySelector: (selector) => (selector === "[data-method-status]" && !options.noStatus ? status : null),
  };
  const document = {
    querySelectorAll: () => [],
    querySelector: (selector) => (selector === "[data-settings-form]" ? form : null),
  };
  const windowListeners = {};
  vm.runInNewContext(source, {
    window: { addEventListener: (name, fn) => { windowListeners[name] = fn; }, location: { reload() {} } },
    document,
  });
  const restore = (value) => {
    // A browser that restores the form checks a choice without a change event.
    choices.forEach((c) => { c.checked = c.value === value; });
    windowListeners.pageshow();
  };
  const choose = (value) => {
    choices.forEach((c) => { c.checked = c.value === value; });
    listeners[value + ":change"]();
  };
  const state = () => fields.map((f) => ({
    disabled: f.input.disabled,
    noteHidden: f.note.hidden,
    describedby: f.input.attributes["aria-describedby"],
  }));
  return { choose, restore, state, status };
}

const out = {};
let page = build({ method: "moving_average" });
out.start = page.state();
page.choose("exponential_smoothing"); out.toExponential = page.state();
page.choose("moving_average"); out.back = page.state();
page = build({ method: "exponential_smoothing" });
out.startExponential = page.state();
page = build({ method: "moving_average" });
page.restore("exponential_smoothing"); out.restored = page.state();
out.restoredStatus = page.status.textContent;
page = build({ method: "moving_average" });
out.statusAtLoad = page.status.textContent;
page.choose("exponential_smoothing"); out.statusToExponential = page.status.textContent;
page.choose("moving_average"); out.statusBack = page.status.textContent;
page = build({ method: "moving_average", noStatus: true });
page.choose("exponential_smoothing"); out.noStatusRegion = page.state();
console.log(JSON.stringify(out));
"""


@pytest.mark.skipif(
    shutil.which("node") is None and not os.environ.get("CI"),
    reason="node is not installed (a CI run fails instead of skipping)",
)
def test_the_script_enables_the_setting_the_chosen_method_uses_before_saving():
    """AD-11, D-4, FR-20 (the hand check of the script, in code): choosing the other method
    enables the setting that method uses and disables the other one at once, shows the note
    «Ikke i bruk …» only on the disabled one and puts it in that field's description; the
    start state follows the saved method, and choosing back restores it."""
    result = subprocess.run(
        ["node", "-e", SETTINGS_DRIVER, finders.find("web/app.js")],
        capture_output=True,
        text=True,
        check=True,
    )
    seen = json.loads(result.stdout)

    moving = [
        {"disabled": False, "noteHidden": True, "describedby": "window-range"},
        {
            "disabled": True,
            "noteHidden": False,
            "describedby": "smoothing_factor-range smoothing_factor-unused",
        },
    ]
    exponential = [
        {
            "disabled": True,
            "noteHidden": False,
            "describedby": "window-range window-unused",
        },
        {
            "disabled": False,
            "noteHidden": True,
            "describedby": "smoothing_factor-range",
        },
    ]
    assert seen["start"] == moving
    assert seen["toExponential"] == exponential
    assert seen["back"] == moving
    assert seen["startExponential"] == exponential
    # A browser that restores the checked choice when the page is shown again, with no change event.
    assert seen["restored"] == exponential
    # Story 4.2, NFR-11: the status region is empty at load and after a restore, and says
    # which two fields a change of method switches, from the page's own labels, hints and
    # notes; a page without the region still switches the fields.
    assert seen["statusAtLoad"] == ""
    assert seen["restoredStatus"] == ""
    assert seen["statusToExponential"] == (
        "Vindu: Ikke i bruk med eksponentiell glatting. Glattingsfaktor: 0,1–0,9."
    )
    assert seen["statusBack"] == (
        "Vindu: 2–12 uker. Glattingsfaktor: Ikke i bruk med glidende gjennomsnitt."
    )
    assert seen["noStatusRegion"] == exponential


@pytest.mark.parametrize("address", ["http://[", "https://x.example/", "//x.example/"])
def test_an_address_that_is_no_address_in_fra_gives_the_overview_not_an_error(
    company, address
):
    """AD-10 (code review of Story 3.1): `fra` is read like `next`, and one that cannot be
    parsed as an address is ignored, not answered with a server error."""
    response = logged_in(company).get(URL, {"fra": address})

    assert response.status_code == 200
    assert (
        '<input type="hidden" name="next" value="/produkter/">'
        in response.content.decode()
    )


def test_the_field_the_selected_method_does_not_use_is_ignored_not_refused(company):
    """FR-20, D-4 (code review of Story 3.1): a no-script user who changes the method leaves a
    value in the field of the old method; it is neither refused above a greyed-out field nor
    saved, and the saved value stays. The same holds the other way round."""
    CompanySettings.objects.create(
        company=company, window=8, smoothing_factor=Decimal("0.7")
    )
    client = logged_in(company)

    to_exponential = client.post(
        URL,
        valid(
            method=defaults.EXPONENTIAL_SMOOTHING, window="99", smoothing_factor="0,5"
        ),
    )
    to_moving = client.post(
        URL, valid(method=defaults.MOVING_AVERAGE, window="6", smoothing_factor="abc")
    )

    assert to_exponential.status_code == 302 and to_moving.status_code == 302
    row = saved(company)
    assert (row.method, row.window, row.smoothing_factor) == (
        defaults.MOVING_AVERAGE,
        6,
        Decimal("0.5"),
    )


def test_the_first_refused_field_gets_the_focus(company):
    """NFR-11, WCAG 2.2 SC 3.3.1 (code review of Story 3.1): after a refusal the first wrong
    field has `autofocus`, and no other field has."""
    html = (
        logged_in(company)
        .post(URL, valid(window="99", safety_margin="-4"))
        .content.decode()
    )

    assert " autofocus" in field_of(html, "window")[0]
    assert " autofocus" not in field_of(html, "safety_margin")[0]
    assert html.count("autofocus") == 1
    assert "autofocus" not in logged_in(company).get(URL).content.decode()


def test_the_script_finds_what_it_needs_inside_each_method_field(company):
    """AD-11, D-4 (code review of Story 3.1): the script reads, inside each `data-used-by`
    wrapper, an input with `data-describedby` that names its range, and a `.field-unused` note
    with an id; a renamed attribute or a note moved out of the wrapper would stop it, and the
    node test only has a fake page."""
    html = logged_in(company).get(URL).content.decode()

    for name, method in (
        ("window", "moving_average"),
        ("smoothing_factor", "exponential_smoothing"),
    ):
        block = re.search(
            rf'<div class="field" data-setting="{name}" data-used-by="{method}">(.*?)\n      </div>',
            html,
            re.DOTALL,
        )[1]
        assert f'data-describedby="{name}-range"' in block
        assert f'<p class="field-hint field-unused" id="{name}-unused"' in block
        assert block.count("<input") == 1
        # Story 4.2: the label and the first hint that are not the note, which the script
        # reads for the status region of a change of method.
        assert re.search(rf'<label for="id_{name}">[^<]+</label>', block)
        assert block.index(f'<p class="field-hint" id="{name}-range">') < block.index(
            f'<p class="field-hint field-unused" id="{name}-unused"'
        )


def test_innstillinger_has_a_status_region_that_is_empty_when_the_page_loads(company):
    """NFR-11, WCAG 2.2 SC 4.1.3 (Story 4.2): the region that the script fills when the
    method changes is in the page from the start, with role="status", empty, out of sight
    and not `hidden` (a hidden live region may not be announced), and the page holds no
    wording for it."""
    html = logged_in(company).get(URL).content.decode()

    assert (
        '<div class="visually-hidden" role="status" data-method-status></div>' in html
    )
    assert html.count("data-method-status") == 1


def test_the_bar_and_the_header_on_the_settings_page_show_the_saved_settings(
    two_companies,
):
    """UX-DR14, UX-DR15 (code review of Story 3.1): the header and the bar of Innstillinger show
    the company's own data week and saved settings, without the button that opens the page, and
    a refused form leaves them as they were."""
    company = two_companies[0].company
    CompanySettings.objects.create(company=company, window=9, safety_margin=33)
    client = logged_in(company)

    for response in (
        client.get(URL),
        client.post(URL, valid(window="6", safety_margin="500")),
    ):
        html = response.content.decode()
        bar = html[html.index('<div class="settings-bar">') :].split("</div>")[0]
        assert "Glidende gjennomsnitt, 9 uker" in bar
        assert f"Sikkerhetsmargin 33{NBSP}%" in bar
        assert "Endre innstillinger" not in bar
        assert "siste registrerte uke: uke 45, 2026" in html
        assert 'aria-current="page"' not in html.split("<main")[0]


def test_a_company_without_sales_weeks_has_no_week_in_the_header(db):
    """AD-8 (code review of Story 3.1): the header of Innstillinger names no data week for a
    company that has no sales week."""
    company = Company.objects.create(customer_number="9100", name="Uten salg")

    html = logged_in(company).get(URL).content.decode()

    assert "Uten salg" in html
    assert "siste registrerte uke" not in html


def test_the_button_keeps_the_search_and_a_save_returns_to_it(company):
    """AD-10 (code review of Story 3.1): from `/produkter/?sok=hammer` the button carries the
    whole address, query included, and «Lagre» returns to the same search."""
    client = logged_in(company)
    bar = client.get("/produkter/", {"sok": "hammer"}).content.decode()
    href = re.search(r'href="(/innstillinger/\?fra=[^"]+)"', bar)[1]

    assert href == f"/innstillinger/?fra={quote('/produkter/?sok=hammer', safe='')}"
    form = client.get(href).content.decode()
    back = re.search(r'name="next" value="([^"]+)"', form)[1]
    assert client.post(URL, valid(next=back))["Location"] == "/produkter/?sok=hammer"


def test_no_input_gives_a_server_error(company):
    """NFR-10 (the fuzz check of Story 3.1): 600 forms with random text, numbers, signs,
    separators, non-ASCII digits, control characters, unknown choices and odd addresses, in
    every field, with fields left out, never give a server error; each is saved (302) or shown
    again with a refusal (200), and the saved row always holds values inside the core's
    ranges. The seed is fixed, so the run is the same every time."""
    import random

    generator = random.Random(3_1)
    pieces = [
        "0",
        "1",
        "9",
        "12",
        "100",
        ",",
        ".",
        "-",
        "+",
        "e",
        " ",
        "\x00",
        "٣",
        "１",
        "abc",
        "ß",
    ]
    addresses = [
        "",
        "/produkter/",
        "http://[",
        "//x.example",
        "/\\x",
        "/produkter/1/#a",
        "\x01",
        "😀",
    ]
    client = logged_in(company)

    def text():
        return "".join(
            generator.choice(pieces) for _ in range(generator.randint(0, 40))
        )

    statuses = set()
    for _ in range(600):
        data = {
            name: text()
            if generator.random() < 0.5
            else generator.choice(["3", "0,3", "10"])
            for name in (
                "window",
                "smoothing_factor",
                "scenario_percentage",
                "safety_margin",
            )
        }
        data["method"] = generator.choice([*defaults.METHODS, "x", text()])
        data["unusual_weeks"] = generator.choice(["included", "excluded", "x", text()])
        data["next"] = generator.choice(addresses)
        data = {name: value for name, value in data.items() if generator.random() < 0.9}

        response = client.post(URL, data)

        assert response.status_code in (200, 302), data
        statuses.add(response.status_code)
    assert statuses == {200, 302}
    row = (
        saved(company)
        if CompanySettings.objects.filter(company=company).exists()
        else None
    )
    if row:
        assert defaults.WINDOW.minimum <= row.window <= defaults.WINDOW.maximum
        assert (
            defaults.SMOOTHING_FACTOR.minimum
            <= row.smoothing_factor
            <= defaults.SMOOTHING_FACTOR.maximum
        )
        assert (
            defaults.SCENARIO_PERCENTAGE.minimum
            <= row.scenario_percentage
            <= defaults.SCENARIO_PERCENTAGE.maximum
        )
        assert (
            defaults.SAFETY_MARGIN.minimum
            <= row.safety_margin
            <= defaults.SAFETY_MARGIN.maximum
        )
