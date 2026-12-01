"""The confirmation after a saved settings change, through the web application (Story 3.2).

FR-21, FR-25, SM-3, AD-2, AD-4, AD-7, NFR-10, UX-DR37. The six FR-21 variants are run as the
user runs them: log in, change a setting on Innstillinger, come back to the page they came
from and read the confirmation. The old and the new values are those of the reference
spreadsheet (AD-17). The page is read through its confirmation block, so the random parts
of a page (the CSRF token, the file times) never decide a result.
"""

import html as html_module
import re
from decimal import Decimal

import pytest
from django.test import Client
from settings_variants import VARIANTS, case, line, stockouts_of, units_of
from test_company_data import add_product

from forecasting import settings_change as change
from web import settings_change as note
from web.models import Company, CompanySettings

NBSP = " "
SCOPE = "Endringen gjelder alle produkter i bedriften."
URL = "/innstillinger/"
PRODUCT = "30001"
PRODUCT_URL = f"/produkter/{PRODUCT}/"
# The values of the confirmation lines, from the workbook (AD-17).
BASE, OPTIMISTIC, PESSIMISTIC, QUANTITY = (
    change.BASE_FORECAST,
    change.OPTIMISTIC,
    change.PESSIMISTIC,
    change.SUGGESTED_ORDER_QUANTITY,
)
E1_BASE = case("E1")["base_forecast"]
E4_QUANTITY = case("E4")["suggested_order_quantity"]
MARGIN_50_QUANTITY = case("FR-21 d")["suggested_order_quantity"]
BLOCK = re.compile(
    r'<div class="confirmation" role="status">\s*<p>(?P<sentence>.*?)</p>\s*'
    r'(?:<ul role="list">(?P<lines>.*?)</ul>\s*)?</div>',
    re.DOTALL,
)


def confirmation_of(response):
    """(the sentence, the lines) of the confirmation on a page, or None."""
    page = response.content.decode()
    found = BLOCK.search(page)
    assert page.count('class="confirmation"') <= 1, "one confirmation block at most"
    if found is None:
        return None
    lines = re.findall(r"<li>(.*?)</li>", found["lines"] or "", re.DOTALL)
    return (
        html_module.unescape(found["sentence"]),
        tuple(html_module.unescape(line) for line in lines),
    )


def company_with(row, units=None, stock=None, stockouts=None):
    """A company with the settings of a spreadsheet case and one product with its series."""
    company = Company.objects.create(customer_number="9100", name="Bekreftelsesbedrift")
    CompanySettings.objects.create(
        company=company,
        method=row["method"],
        window=row["window"],
        smoothing_factor=Decimal(str(row["smoothing_factor"])),
        unusual_weeks_included=row["unusual_weeks_setting"] == "included",
        scenario_percentage=row["scenario_percentage"],
        safety_margin=row["safety_margin"],
    )
    add_product(
        company,
        PRODUCT,
        units or units_of(row),
        stock=row["stock_on_hand"] if stock is None else stock,
        stockouts=stockouts_of(row) if stockouts is None else stockouts,
    )
    return company


def logged_in(company):
    client = Client()
    client.force_login(company)
    return client


def form_for(row, next_page=PRODUCT_URL, **changes):
    """The form of Innstillinger as a browser sends it for a spreadsheet case: the field of
    the method that is not used is disabled, so it is not sent."""
    data = {
        "method": row["method"],
        "scenario_percentage": str(row["scenario_percentage"]),
        "safety_margin": str(row["safety_margin"]),
        "unusual_weeks": "included"
        if row["unusual_weeks_setting"] == "included"
        else "excluded",
        "next": next_page,
    }
    if row["method"] == "moving_average":
        data["window"] = str(row["window"])
    else:
        data["smoothing_factor"] = str(row["smoothing_factor"]).replace(".", ",")
    data.update(changes)
    return data


def save(client, data):
    """The save and the page it returns to, as the browser follows the redirect."""
    response = client.post(URL, data, follow=True)
    assert response.status_code == 200
    return response


@pytest.mark.parametrize("variant", VARIANTS, ids=lambda variant: variant.name)
def test_each_fr_21_variant_confirms_the_old_and_the_new_value_of_the_spreadsheet(
    db, variant
):
    """FR-21, FR-25, SM-3, AD-17: change each setting for the product it affects, from
    the product screen's settings bar to Innstillinger and back, and the screen says the
    old and the new value that the workbook records, in the order of the table."""
    before_row, after_row = case(variant.before), case(variant.after)
    client = logged_in(company_with(before_row))

    response = save(client, form_for(after_row))

    assert response.redirect_chain[-1][0] == PRODUCT_URL
    sentence, lines = confirmation_of(response)
    assert sentence.startswith("Innstillingen er endret: ")
    assert lines == tuple(
        line(name, before_row[column], after_row[column])
        for name, column in variant.values
    )


def test_the_confirmation_says_what_the_catalogue_says(db):
    """FR-21, UX-DR37: «Innstillingen er endret: sikkerhetsmargin er nå 50 %.» and
    «Foreslått bestillingsmengde: 11 → 17», first in the product area, as a status."""
    client = logged_in(company_with(case("E4")))

    response = save(client, form_for(case("FR-21 d")))

    assert confirmation_of(response) == (
        f"Innstillingen er endret: sikkerhetsmargin er nå 50{NBSP}%.",
        (line(QUANTITY, E4_QUANTITY, MARGIN_50_QUANTITY),),
    )
    assert re.search(
        r'<main class="detail"[^>]*>\s*<div class="confirmation" role="status">',
        response.content.decode(),
    )


def test_the_value_on_the_product_screen_changes_with_the_confirmation(db):
    """FR-21, FR-25, SM-3: the order quantity that the screen shows is the new one, 17,
    and not 11, when the confirmation says so."""
    client = logged_in(company_with(case("E4")))
    before = client.get(PRODUCT_URL).content.decode()
    assert re.search(rf'class="quantity[^"]*">{E4_QUANTITY}</b>', before)

    after = save(client, form_for(case("FR-21 d"))).content.decode()

    assert re.search(rf'class="quantity[^"]*">{MARGIN_50_QUANTITY}</b>', after)


def test_the_whole_core_flow_from_the_login(two_companies):
    """SM-3, FR-21: log in with the real password, open a product, change the safety margin
    on Innstillinger and see the changed value and the confirmation."""
    company = two_companies[0].company
    add_product(company, "10099", units_of(case("E4")), stock=5)
    client = Client()
    login = client.post("/", {"customer_number": "1001", "password": "testbedrift-a"})
    assert login.status_code == 302

    page = client.get("/produkter/10099/")
    assert page.status_code == 200
    assert confirmation_of(page) is None
    saved = save(client, form_for(case("FR-21 d"), next_page="/produkter/10099/"))

    assert confirmation_of(saved)[1] == (
        line(QUANTITY, E4_QUANTITY, MARGIN_50_QUANTITY),
    )
    assert re.search(
        rf'class="quantity[^"]*">{MARGIN_50_QUANTITY}</b>', saved.content.decode()
    )


def test_it_is_shown_once(db):
    """FR-21, UX-DR37: a reload, the next page and the overview show no confirmation."""
    client = logged_in(company_with(case("E4")))
    first = save(client, form_for(case("FR-21 d")))
    assert confirmation_of(first) is not None

    assert confirmation_of(client.get(PRODUCT_URL)) is None
    assert confirmation_of(client.get("/produkter/")) is None
    assert confirmation_of(client.get(PRODUCT_URL)) is None


def test_a_head_request_does_not_use_it_up(db):
    """FR-21, NFR-10: only a page that is read (GET) takes the note out."""
    client = logged_in(company_with(case("E4")))
    client.post(URL, form_for(case("FR-21 d")))

    assert client.head(PRODUCT_URL).status_code == 200
    assert confirmation_of(client.get(PRODUCT_URL)) is not None


def test_an_unknown_product_does_not_use_it_up(db):
    """FR-21, AD-7: the page of an unknown address shows no confirmation and keeps it for
    the next page."""
    client = logged_in(company_with(case("E4")))
    client.post(URL, form_for(case("FR-21 d")))

    assert client.get("/produkter/99999/").status_code == 404
    assert confirmation_of(client.get(PRODUCT_URL)) is not None


def test_a_value_that_does_not_change_ends_with_unchanged(db):
    """FR-21, UX-DR37: unusual weeks off for a product with none changes nothing, and the
    line says «(uendret)»."""
    client = logged_in(company_with(case("E1")))

    response = save(client, form_for(case("E1"), unusual_weeks="excluded"))

    assert confirmation_of(response) == (
        "Innstillingen er endret: uvanlige uker holdes nå utenfor.",
        (line(BASE, E1_BASE, E1_BASE, unchanged=True),),
    )


def test_a_change_that_removes_or_gives_a_forecast_shows_a_dash(db):
    """FR-21, FR-8: a window of 12 on 8 weeks leaves no forecast, and going back gives it
    again; «–» stands for the missing value in both directions."""
    client = logged_in(company_with(case("E1")))

    removed = save(client, form_for(case("E1"), window="12"))
    given = save(client, form_for(case("E1"), window="3"))

    assert confirmation_of(removed)[1] == (line(BASE, E1_BASE, None),)
    assert confirmation_of(given)[1] == (line(BASE, None, E1_BASE),)


def test_several_settings_in_one_save_give_one_sentence_and_the_union_of_the_lines(db):
    """FR-21: scenario percentage and safety margin together name both settings and list
    the optimistic, the pessimistic and the order quantity once each."""
    client = logged_in(company_with(case("E4")))

    response = save(
        client, form_for(case("E4"), scenario_percentage="20", safety_margin="50")
    )

    assert confirmation_of(response) == (
        (
            f"Innstillingene er endret: scenarioprosent er nå 20{NBSP}% og "
            f"sikkerhetsmargin er nå 50{NBSP}%."
        ),
        (
            line(OPTIMISTIC, case("E3")["optimistic"], case("FR-21 c")["optimistic"]),
            line(
                PESSIMISTIC, case("E3")["pessimistic"], case("FR-21 c")["pessimistic"]
            ),
            line(QUANTITY, E4_QUANTITY, MARGIN_50_QUANTITY),
        ),
    )


def test_from_the_overview_only_the_sentence_is_shown(db):
    """FR-21, AD-2, UX-DR37: a page without a product has no product to compare, so only the
    line that names the new setting is shown."""
    client = logged_in(company_with(case("E4")))

    response = save(client, form_for(case("FR-21 d"), next_page="/produkter/"))

    assert confirmation_of(response) == (
        f"Innstillingen er endret: sikkerhetsmargin er nå 50{NBSP}%.",
        (),
    )
    assert re.search(
        r'<main class="detail"[^>]*>\s*<div class="confirmation"',
        response.content.decode(),
    )


def test_a_company_without_products_still_gets_the_sentence(db):
    """FR-21, UX-DR45: the overview of a company with no products keeps one column, and the
    confirmation stands first in it."""
    company = Company.objects.create(customer_number="9200", name="Tom bedrift")
    client = logged_in(company)

    response = save(client, form_for(case("FR-21 d")) | {"next": "/produkter/"})

    assert confirmation_of(response)[0].startswith("Innstillingen er endret: ")
    assert re.search(
        r'<main class="page">\s*<div class="confirmation"', response.content.decode()
    )


def test_a_save_that_changes_nothing_says_so(db):
    """FR-21, NFR-10: a second save of the same values is told, so «Lagre» never ends in
    silence, and the product's values are not listed."""
    client = logged_in(company_with(case("E4")))

    response = save(client, form_for(case("E4")))

    assert confirmation_of(response) == ("Ingen innstillinger er endret.", ())


def test_a_double_submit_still_confirms_the_whole_change(db):
    """FR-21, NFR-10: two saves of the same form, as a double click sends, give the change
    from the first before, not «Ingen innstillinger er endret.»."""
    client = logged_in(company_with(case("E4")))
    data = form_for(case("FR-21 d"))
    client.post(URL, data)

    second = client.post(URL, data, follow=True)

    assert confirmation_of(second) == (
        f"Innstillingen er endret: sikkerhetsmargin er nå 50{NBSP}%.",
        (line(QUANTITY, E4_QUANTITY, MARGIN_50_QUANTITY),),
    )


def test_a_change_that_is_undone_before_the_next_page_says_nothing_changed(db):
    """FR-21: 10 → 50 → 10 before any page is read is no change at all."""
    client = logged_in(company_with(case("E4")))
    client.post(URL, form_for(case("FR-21 d")))

    response = save(client, form_for(case("E4")))

    assert confirmation_of(response) == ("Ingen innstillinger er endret.", ())


def test_a_refused_form_leaves_no_confirmation(db):
    """FR-20, FR-21: a form that is refused saves nothing and confirms nothing."""
    client = logged_in(company_with(case("E4")))

    refused = client.post(URL, form_for(case("E4"), safety_margin="101"))

    assert refused.status_code == 200
    assert confirmation_of(client.get(PRODUCT_URL)) is None


def test_an_old_note_is_dropped_without_an_error(db):
    """FR-21, NFR-10: a note that nobody took out is not shown ten minutes later."""
    client = logged_in(company_with(case("E4")))
    client.post(URL, form_for(case("FR-21 d")))
    session = client.session
    session[note.KEY]["at"] -= note.MAX_AGE_SECONDS + 5
    session.save()

    response = client.get(PRODUCT_URL)

    assert response.status_code == 200
    assert confirmation_of(response) is None


@pytest.mark.parametrize("damaged", ["garbage", {"at": "x"}, {"at": 1, "settings": []}])
def test_a_damaged_note_is_dropped_without_an_error(db, damaged):
    """FR-21, NFR-10: a note the page cannot read gives the page, not a 500."""
    client = logged_in(company_with(case("E4")))
    session = client.session
    session[note.KEY] = damaged
    session.save()

    for url in (PRODUCT_URL, "/produkter/"):
        response = client.get(url)
        assert response.status_code == 200
        assert confirmation_of(response) is None


def test_only_the_settings_before_the_save_are_kept_and_no_result(db):
    """FR-21, AD-2: the session holds the settings from before the save, the time and the page, and
    nothing that the core calculated."""
    client = logged_in(company_with(case("E4")))
    client.post(URL, form_for(case("FR-21 d")))

    kept = client.session[note.KEY]

    assert set(kept) == {"at", "path", "settings"}
    assert kept["settings"]["safety_margin"] == case("E4")["safety_margin"]
    assert kept["settings"]["scenario_percentage"] == case("E4")["scenario_percentage"]
    stored = repr(dict(client.session.items()))
    for result_word in ("base_forecast", "suggested_order_quantity", "optimistic"):
        assert result_word not in stored


def test_company_a_confirmation_is_never_shown_to_company_b(two_companies):
    """FR-2, AD-7, SM-4: A's saved change is A's alone; B's pages show no confirmation and
    B's settings are unchanged, and A still gets its own."""
    a, b = two_companies[0].company, two_companies[1].company
    add_product(a, "10099", units_of(case("E4")), stock=5)
    client_a, client_b = logged_in(a), logged_in(b)
    b_before = CompanySettings.objects.filter(company=b).values().first()

    client_a.post(URL, form_for(case("FR-21 d"), next_page="/produkter/10099/"))

    assert confirmation_of(client_b.get("/produkter/")) is None
    assert confirmation_of(client_b.get("/produkter/20001/")) is None
    assert CompanySettings.objects.filter(company=b).values().first() == b_before
    assert confirmation_of(client_a.get("/produkter/10099/")) is not None


def test_a_logout_and_login_show_no_old_confirmation(db):
    """FR-21, FR-22: the note belongs to the session, so a new login starts without one,
    and the saved settings stay (SM-5)."""
    company = company_with(case("E4"))
    client = logged_in(company)
    client.post(URL, form_for(case("FR-21 d")))
    client.post("/logg-ut/")

    client.force_login(company)

    assert confirmation_of(client.get(PRODUCT_URL)) is None
    assert CompanySettings.objects.get(company=company).safety_margin == 50


def test_every_place_where_settings_change_says_the_change_applies_to_every_product(db):
    """FR-21: the settings bar of the overview and of a product screen and Innstillinger
    all say «Endringen gjelder alle produkter i bedriften.»"""
    client = logged_in(company_with(case("E4")))

    for url in ("/produkter/", PRODUCT_URL, URL):
        assert SCOPE in client.get(url).content.decode(), url


def test_another_page_shows_nothing_and_takes_the_confirmation_with_it(db):
    """FR-21, UX-DR37: a save that returns to a product screen is not confirmed on the
    overview, and the product screen shows nothing afterwards; the reverse holds too."""
    client = logged_in(company_with(case("E4")))
    client.post(URL, form_for(case("FR-21 d")))

    assert confirmation_of(client.get("/produkter/")) is None
    assert confirmation_of(client.get(PRODUCT_URL)) is None

    client.post(URL, form_for(case("E4"), next_page="/produkter/"))
    assert confirmation_of(client.get(PRODUCT_URL)) is None
    assert confirmation_of(client.get("/produkter/")) is None


def test_a_query_on_the_page_does_not_change_which_page_the_note_is_for(db):
    """FR-21, AD-10: a save that returns to the overview with a search is confirmed there."""
    client = logged_in(company_with(case("E4")))

    response = save(client, form_for(case("FR-21 d"), next_page="/produkter/?sok=P3"))

    assert confirmation_of(response) is not None


def test_a_save_that_fails_leaves_no_confirmation(db, monkeypatch):
    """FR-21, NFR-10: when writing the settings raises, the note is not kept, so no
    later page confirms a change that never happened."""
    client = logged_in(company_with(case("E4")))
    client.raise_request_exception = False

    def fail(*args, **kwargs):
        raise RuntimeError("the database refused")

    monkeypatch.setattr("web.queries.save_settings", fail)
    assert client.post(URL, form_for(case("FR-21 d"))).status_code == 500
    monkeypatch.undo()

    assert note.KEY not in client.session
    assert confirmation_of(client.get(PRODUCT_URL)) is None
