"""The core flow of SM-3, run through the web application (Story 3.3).

SM-3, FR-21, FR-25, DR-6, SM-C2: log in with the real password, open a product, check the
sales history, the forecast calculation and the scenarios, change the forecasting method, the
safety margin and the unusual-weeks setting, and see each affected value change. Every
number is read from the reference spreadsheet (AD-17): the three products are built from E1,
E4 and E8, which share the settings of the company's defaults, so each change is compared
with the pair of cases the workbook records for it. When this test and SM-1 pass, the Must
scope has passed its gate and the Should work may start.
"""

import html as html_module
import re

from django.test import Client
from settings_variants import case, line, shown, units_of
from test_company_data import add_product
from test_settings_confirmation import (
    confirmation_of,
    form_for,
    logged_in,
    save,
)
from test_unusual_weeks_switch import EXCLUDED, INCLUDED, read, toggle

from forecasting import settings_change as change

BASE, QUANTITY = change.BASE_FORECAST, change.SUGGESTED_ORDER_QUANTITY
METHOD_PRODUCT, MARGIN_PRODUCT, UNUSUAL_PRODUCT = "40001", "40002", "40003"
LOGIN = {"customer_number": "1001", "password": "testbedrift-a"}


def text_of(response):
    """The page as plain text, so that a number or a sentence can be looked for in it."""
    page = re.sub(r"<[^>]+>", " ", response.content.decode())
    return " ".join(html_module.unescape(page).split())


def quantity_of(response):
    """The suggested order quantity as the product screen shows it."""
    return re.search(r'class="quantity[^"]*">([^<]*)</b>', response.content.decode())[1]


def sold_of(response):
    """The units of the sales history in the worksheet's row «Solgt», week by week."""
    page = response.content.decode()
    row = re.search(r'<th scope="row">Solgt</th>(.*?)</tr>', page, re.DOTALL)[1]
    return re.findall(r"<td>(.*?)</td>", row)


def calculation_of(response):
    """The line of «Prognoseutregning»: the formula with the base forecast."""
    page = response.content.decode()
    heading = page.index('id="s-calc"')
    return html_module.unescape(
        re.search(r'<p class="calc">(.*?)</p>', page[heading:], re.DOTALL)[1]
    )


def test_the_whole_core_flow_of_sm_3_from_the_login_to_each_changed_value(
    two_companies,
):
    """SM-3 (FR-1, FR-10, FR-20, FR-21, FR-24, FR-25, FR-35): the flow in the order of UJ-1."""
    company = two_companies[0].company
    e1, e4, e8 = case("E1"), case("E4"), case("E8 (included)")
    add_product(company, METHOD_PRODUCT, units_of(e1), stock=e1["stock_on_hand"])
    add_product(company, MARGIN_PRODUCT, units_of(e4), stock=e4["stock_on_hand"])
    add_product(company, UNUSUAL_PRODUCT, units_of(e8), stock=e8["stock_on_hand"])
    client = Client()

    # Log in with the real password and land on the product overview.
    login = client.post("/", LOGIN)
    assert login.status_code == 302
    assert login["Location"] == "/produkter/"
    assert (
        f"/produkter/{UNUSUAL_PRODUCT}/" in read(client, "/produkter/").content.decode()
    )

    # Open a product: the sales history, the forecast calculation and the scenarios.
    product = read(client, f"/produkter/{UNUSUAL_PRODUCT}/")
    page = text_of(product)
    assert "Hva skjer med salget?" in page
    assert sold_of(product) == [str(units) for units in units_of(e8)]
    assert "Prognoseutregning" in page
    assert shown(BASE, e8["base_forecast"]) in calculation_of(product)
    assert "Ukeprognoser og scenarioer" in page
    for scenario in ("Optimistisk", "Normal", "Pessimistisk"):
        assert scenario in page
    assert confirmation_of(product) is None

    # Unusual weeks: left out, then taken in again, from the switch below the chart.
    after = case("E8 (excluded)")
    off = toggle(client, product, EXCLUDED)
    assert confirmation_of(off)[1] == (
        line(BASE, e8["base_forecast"], after["base_forecast"]),
    )
    assert shown(BASE, after["base_forecast"]) in calculation_of(off)
    on = toggle(client, off, INCLUDED)
    assert confirmation_of(on)[1] == (
        line(BASE, after["base_forecast"], e8["base_forecast"]),
    )
    assert shown(BASE, e8["base_forecast"]) in calculation_of(on)

    # Safety margin: the suggested order quantity of E4 changes with the margin.
    margin_page = f"/produkter/{MARGIN_PRODUCT}/"
    assert quantity_of(read(client, margin_page)) == shown(
        QUANTITY, e4["suggested_order_quantity"]
    )
    larger = case("FR-21 d")
    changed = save(client, form_for(larger, next_page=margin_page))
    assert confirmation_of(changed)[1] == (
        line(
            QUANTITY, e4["suggested_order_quantity"], larger["suggested_order_quantity"]
        ),
    )
    assert quantity_of(changed) == shown(QUANTITY, larger["suggested_order_quantity"])

    # Forecasting method: the base forecast of E1 becomes that of E2, the margin unchanged.
    method_page = f"/produkter/{METHOD_PRODUCT}/"
    assert shown(BASE, e1["base_forecast"]) in calculation_of(read(client, method_page))
    smoothed = case("E2")
    swapped = save(
        client,
        form_for(
            smoothed, next_page=method_page, safety_margin=str(larger["safety_margin"])
        ),
    )
    assert confirmation_of(swapped)[1] == (
        line(BASE, e1["base_forecast"], smoothed["base_forecast"]),
    )
    assert shown(BASE, smoothed["base_forecast"]) in calculation_of(swapped)
    assert "Eksponentiell glatting" in text_of(swapped)


def test_a_change_from_the_switch_is_seen_on_the_settings_bar_of_every_page(
    two_companies,
):
    """FR-21: one change, every product and the settings bar follow at once (SM-3)."""
    company = two_companies[0].company
    e8 = case("E8 (included)")
    add_product(company, UNUSUAL_PRODUCT, units_of(e8), stock=e8["stock_on_hand"])
    client = logged_in(company)

    toggle(client, read(client, f"/produkter/{UNUSUAL_PRODUCT}/"), EXCLUDED)

    for path in ("/produkter/", "/produkter/10001/", "/innstillinger/"):
        assert "holdes utenfor" in text_of(read(client, path))
