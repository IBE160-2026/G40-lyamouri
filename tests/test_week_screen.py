"""«Denne uken», the review of the week's products and the search (Story 2.11).

FR-2, FR-24, NFR-6, NFR-8, NFR-11, AD-2, AD-4, UX-DR7, UX-DR9, UX-DR19, UX-DR32 to
UX-DR36, UX-DR43 to UX-DR45. The expected figures of Testbedrift A are the mockup's and
the core's (AD-17); the Message Catalogue texts are written out, as the catalogue fixes
them.
"""

import re
from pathlib import Path

import answer_key
import pytest
from django.contrib.staticfiles import finders
from django.db import connection
from django.test import Client
from django.test.utils import CaptureQueriesContext
from test_company_data import add_product
from test_product_list import groups_of, page, plain

from explanation import product_list, week
from web import company_data
from web.models import Company
from web.search import MAX_LENGTH

PRODUCT_ID = re.compile(r"/produkter/(\d+)/")
TOUCH_FREE = re.compile(r'tabindex="[1-9]')


@pytest.fixture
def seeded_a(seeded):
    company = Company.objects.get(customer_number="1001")
    return company, page(company)


def app_js():
    """The source of app.js, found through the static finders."""
    found = finders.find("web/app.js")
    assert found, "web/app.js is not found by the static finders"
    return Path(found).read_text(encoding="utf-8")


def week_part(html):
    """The panel «Denne uken» of the overview page."""
    return html.split('<section class="panel start"')[1].split("</section>")[0]


def figures_of(html):
    """The (label, number) of each week figure, in page order."""
    return [
        (plain(label), plain(number))
        for label, number in re.findall(
            r"<div><dt>(.*?)</dt><dd>(.*?)</dd></div>", week_part(html), re.DOTALL
        )
    ]


def mockup_start():
    """The panel «Denne uken» of the approved mockup, screen 1."""
    html = answer_key.MOCKUP.read_text(encoding="utf-8")
    return html.split('<section class="panel start"')[1].split("</section>")[0]


def small_company(db, products, customer_number="9100"):
    """A company whose products are (number, units, stock) rows ending in week 45 of 2026."""
    company = Company.objects.create(customer_number=customer_number, name="Liten")
    for number, units, stock in products:
        add_product(company, number, units, stock=stock)
    return company


def review_of(html):
    """The progress text, the kinds of the segments and the links of the product header."""
    block = re.search(r'<div class="review">(.*?)</div>', html, re.DOTALL)
    if block is None:
        return None
    inner = block[1]
    text = re.search(r'<span class="progress-text">(.*?)</span>', inner)
    return {
        "text": text and text[1],
        "segments": re.findall(r'<i class="seg-(\w+)"></i>', inner),
        "label": (
            re.search(r'<nav class="neighbours" aria-label="([^"]*)"', inner)
            or [None, None]
        )[1],
        "links": [
            (PRODUCT_ID.search(href)[1], plain(inner_text))
            for href, inner_text in re.findall(
                r'<a href="([^"]*)">(.*?)</a>', inner, re.DOTALL
            )
        ],
    }


def order_soon_company(db, count=3):
    """`count` products to order soon (the stock 0, 3, 6 …, so their weeks of cover rise),
    one without a forecast and one with nothing to order."""
    rows = [(f"{10001 + n}", (10, 10, 10), n * 3) for n in range(count)]
    rows += [(f"{10001 + count}", (), 3), (f"{10002 + count}", (10, 10, 10), 100)]
    return small_company(db, rows)


# «Denne uken».


def test_the_overview_has_denne_uken_with_the_mockups_title_line_and_steps(seeded_a):
    """FR-24, UX-DR9, UX-DR32: «Denne uken» is the one h1, followed by the line of the
    mockup and the two steps with the titles and meta lines of the mockup; step 1 is the
    current one and step 2 is a link to the first product of the review."""
    company, html = seeded_a
    mockup = mockup_start()
    overview = company_data.load_company_data(company).overview

    assert html.count("<h1") == 1
    assert '<h1 id="t-week">Denne uken</h1>' in html
    assert plain(re.search(r'<p class="lead">(.*?)</p>', html)[1]) == plain(
        re.search(r'<p class="lead">(.*?)</p>', mockup)[1]
    )
    path = week_part(html).split('<ol class="path" role="list">')[1].split("</ol>")[0]
    steps = re.findall(
        r"<li( class=\"now\" aria-current=\"step\")?>(.*?)</li>", path, re.DOTALL
    )
    assert [bool(current) for current, _ in steps] == [True, False]
    mockup_steps = re.findall(r"<b>(.*?)</b><small>(.*?)</small>", mockup)[:2]
    assert [
        (
            plain(re.search(r"<b>(.*?)</b>", body)[1]),
            plain(re.search(r"<small>(.*?)</small>", body)[1]),
        )
        for _, body in steps
    ] == mockup_steps
    first = overview.review_sequence[0]
    assert f'<a href="/produkter/{first}/">Gå gjennom produktene</a>' in html
    assert "Ta med den samlede bestillingsoversikten" not in html


def test_the_four_figures_are_plain_text_with_the_mockups_numbers(seeded_a):
    """FR-24, UX-DR9, UX-DR33, UX-DR46: the products to order soon, the units suggested in
    total and the products without a forecast are the mockup's, and the products with a
    warning are counted from the results of the core; none of them is a link."""
    company, html = seeded_a
    mockup = answer_key.mockup_overview()
    results = company_data.load_company_data(company).results
    warned = sum(1 for result in results.values() if result.warnings)

    assert figures_of(html) == [
        ("produkter bør bestilles snart", str(mockup["order_soon"])),
        ("enheter foreslått totalt", str(mockup["units"])),
        ("produkt uten prognose", str(mockup["without_forecast"])),
        ("produkter med varsel", str(warned)),
    ]
    assert "<a" not in re.search(r'<dl class="stats">(.*?)</dl>', html, re.DOTALL)[1]


def test_the_button_starts_with_the_first_product_to_order_soon(seeded_a):
    """FR-24, UX-DR9: the one primary button reads «Start med [first product]» and opens the
    first product of «Bestill snart», the same as step 2 of the path."""
    company, html = seeded_a
    data = company_data.load_company_data(company)
    first = data.overview.order_soon[0]
    name = next(p.name for p in data.product_list if p.product_number == first)

    assert html.count("button-primary") == 1
    assert (
        f'<a class="button-primary start-link" href="/produkter/{first}/">Start med {name}</a>'
        in html
    )
    assert first == data.overview.review_sequence[0]


def test_the_trust_legend_has_the_three_labels_and_conditions_of_the_mockup(seeded_a):
    """UX-DR9, UX-DR20: «Slik leser du tillitsmerket» holds the labels Høy, Middels and Lav
    with the mockup's conditions, drawn by the trust label component."""
    _, html = seeded_a
    legend = week_part(html).split('<h2 class="legend-title">')[1]
    mockup = mockup_start().split("<h2>Slik leser du tillitsmerket</h2>")[1]

    assert legend.startswith("Slik leser du tillitsmerket</h2>")
    assert [plain(item) for item in re.findall(r"</svg>(\w+)</span>", legend)] == [
        "Høy",
        "Middels",
        "Lav",
    ]
    assert [
        plain(c) for c in re.findall(r"</span>\s*<span>(.*?)</span></li>", legend)
    ] == [plain(c) for c in re.findall(r"</span><span>(.*?)</span></li>", mockup)]
    assert legend.count('class="pill pill-') == 3


def test_the_list_is_on_the_left_and_the_week_on_the_right_in_the_order_of_tab(
    seeded_a,
):
    """UX-DR7, UX-DR43, NFR-11: the HTML order is the header, the settings bar, the list and
    the week, which is also the order of Tab in one column, with the skip link first; no
    tab stop is set by hand except the scroll region of the week."""
    _, html = seeded_a

    positions = [
        html.index('<header class="app-header">'),
        html.index('class="settings-bar"'),
        html.index('<nav class="list" aria-label="Produkter" data-product-list>'),
        html.index(
            '<main class="detail" id="denne-uken" aria-labelledby="t-week" tabindex="0">'
        ),
    ]
    assert positions == sorted(positions)
    assert not TOUCH_FREE.search(html)
    assert '<body class="has-shell">' in html


def test_the_overview_has_a_skip_link_to_denne_uken_that_comes_first(seeded_a):
    """UX-DR44, UX-DR43, NFR-11 (code review): «Gå til Denne uken» is the first focusable
    element, before the header, and leads to the `main` that holds «Denne uken», so a
    keyboard user does not pass the list of products to reach «Start med …»."""
    _, html = seeded_a

    assert '<a class="skip-link" href="#denne-uken">Gå til Denne uken</a>' in html
    assert html.index('class="skip-link"') < html.index('<header class="app-header">')
    assert re.search(
        r'<main class="detail" id="denne-uken" aria-labelledby="t-week"', html
    )
    assert html.count("skip-link") == 1


def test_a_company_without_products_has_no_skip_link(db):
    """UX-DR44, UX-DR45: with no «Denne uken» there is nothing to skip to."""
    company = Company.objects.create(customer_number="9104", name="Tom")

    assert "skip-link" not in page(company)


def test_denne_uken_is_named_by_its_main_and_the_panel_adds_no_second_region(seeded_a):
    """NFR-11, UX-DR44 (code review): the `main` is named by the h1, and the panel inside
    it has no name of its own, so no two regions carry the same name."""
    _, html = seeded_a

    assert html.count('aria-labelledby="t-week"') == 1
    assert '<section class="panel start">' in html


def test_the_page_loads_the_one_script_and_no_inline_script(seeded_a):
    """AD-11, NFR-1: the overview links app.js, and holds no script of its own."""
    _, html = seeded_a

    assert len(re.findall(r"<script", html)) == 1
    assert re.search(r'<script src="/static/web/app\.js\?v=\d+" defer></script>', html)


def test_a_company_with_one_of_each_has_the_singular_labels(db):
    """UX-DR33, AD-4: one product to order soon with 11 units, one without a forecast and
    one with a warning read «1 produkt …» and «11 enheter …»; the other counts use the
    plural."""
    company = small_company(
        db,
        [("10001", (10, 10, 10), 0), ("10002", (), 3), ("10003", (10, 10, 10), 100)],
    )

    assert figures_of(page(company)) == [
        ("produkt bør bestilles snart", "1"),
        ("enheter foreslått totalt", "11"),
        ("produkt uten prognose", "1"),
        ("produkt med varsel", "1"),
    ]


def test_with_nothing_to_order_soon_the_group_is_absent_and_the_first_figure_is_0(db):
    """FR-24, UX-DR9, UX-DR45: no «Bestill snart» group, the first figure is 0 and in the
    plural, and the button starts with the first product without a forecast."""
    company = small_company(db, [("10002", (), 3), ("10003", (10, 10, 10), 100)])

    html = page(company)

    assert [key for key, _, _, _ in groups_of(html)] == ["without_forecast", "others"]
    assert figures_of(html)[:2] == [
        ("produkter bør bestilles snart", "0"),
        ("enheter foreslått totalt", "0"),
    ]
    assert (
        '<a class="button-primary start-link" href="/produkter/10002/">Start med P10002</a>'
        in html
    )
    assert '<a href="/produkter/10002/">Gå gjennom produktene</a>' in html


def test_with_both_groups_empty_the_button_opens_the_first_product_in_r_12_order(db):
    """FR-24, UX-DR9 (decision 1): with only «Øvrige produkter» the button reads «Start
    med» the first product in R-12 order, step 2 opens the same product, and that product
    shows no progress bar."""
    company = small_company(
        db, [("10005", (10, 10, 10), 100), ("10003", (10, 10, 10), 100)]
    )

    html = page(company)

    assert [key for key, _, _, _ in groups_of(html)] == ["others"]
    assert (
        '<a class="button-primary start-link" href="/produkter/10003/">Start med P10003</a>'
        in html
    )
    assert '<a href="/produkter/10003/">Gå gjennom produktene</a>' in html
    assert review_of(page(company, "/produkter/10003/")) == {
        "text": None,
        "segments": [],
        "label": "Forrige og neste produkt",
        "links": [("10005", "P10005 →")],
    }


def test_a_company_without_a_sales_week_has_no_line_but_still_has_denne_uken(db):
    """UX-DR9, AD-8: with products but no sales week there is no week to name, so the
    line is left out and the rest of «Denne uken» stays."""
    company = Company.objects.create(customer_number="9101", name="Uten uker")
    add_product(company, "10001", (), stock=4)

    html = page(company)

    assert '<h1 id="t-week">Denne uken</h1>' in html
    assert 'class="lead"' not in html
    assert "Bestillingsforslag" not in html


# The progress bar and the previous and next links.


def test_the_progress_bar_shows_the_place_in_bestill_snart(db):
    """FR-24, UX-DR34: the second of three products to order soon reads «Gå gjennom
    produktene: produkt 2 av 3 som bør bestilles snart», with one segment each: the first
    done, the second current and the third plain."""
    company = order_soon_company(db)

    review = review_of(page(company, "/produkter/10002/"))

    assert review["text"] == (
        "Gå gjennom produktene: produkt 2 av 3 som bør bestilles snart"
    )
    assert review["segments"] == ["done", "now", "rest"]


def test_the_progress_bar_counts_the_products_without_a_forecast_apart(db):
    """FR-24, UX-DR34: the one product without a forecast is «produkt 1 av 1 uten prognose»,
    counted within its own group, with one current segment."""
    company = order_soon_company(db)

    review = review_of(page(company, "/produkter/10004/"))

    assert review["text"] == "Gå gjennom produktene: produkt 1 av 1 uten prognose"
    assert review["segments"] == ["now"]


def test_the_other_products_have_no_progress_bar_but_still_have_neighbours(db):
    """UX-DR34, UX-DR35: «Øvrige produkter» show no bar and no progress text, and the
    previous and next links stay."""
    company = order_soon_company(db)

    review = review_of(page(company, "/produkter/10005/"))

    assert review["text"] is None
    assert review["segments"] == []
    assert review["links"] == [("10004", "← P10004")]


def test_a_long_group_has_eight_segments_with_the_current_one_by_proportion(db):
    """UX-DR34 (decision 2): the 7th of 10 products to order soon has 8 segments, the
    current one at floor(6 × 8 / 10) = 4, and the text still says «produkt 7 av 10»."""
    company = small_company(db, [(f"{10001 + n}", (10, 10, 10), n) for n in range(10)])

    review = review_of(page(company, "/produkter/10007/"))

    assert review["text"].endswith("produkt 7 av 10 som bør bestilles snart")
    assert review["segments"] == ["done"] * 4 + ["now"] + ["rest"] * 3


def test_the_links_go_to_the_previous_and_next_product_across_all_groups(db):
    """FR-24, UX-DR35: the links name the products and go to the previous and next in R-12
    order across the groups: the last product to order soon is followed by the one without
    a forecast and that one is followed by the others; the first has no previous link and
    the last has no next link."""
    company = order_soon_company(db)

    assert review_of(page(company, "/produkter/10001/"))["links"] == [
        ("10002", "P10002 →")
    ]
    assert review_of(page(company, "/produkter/10003/"))["links"] == [
        ("10002", "← P10002"),
        ("10004", "P10004 →"),
    ]
    assert review_of(page(company, "/produkter/10004/"))["links"] == [
        ("10003", "← P10003"),
        ("10005", "P10005 →"),
    ]
    assert review_of(page(company, "/produkter/10005/"))["links"] == [
        ("10004", "← P10004")
    ]


def test_the_links_are_in_a_labeled_navigation_with_the_arrows_hidden_from_readers(db):
    """UX-DR35, UX-DR44: the navigation is labeled «Forrige og neste produkt», and the
    arrows are decoration beside the names."""
    company = order_soon_company(db)

    html = page(company, "/produkter/10002/")

    assert review_of(html)["label"] == "Forrige og neste produkt"
    assert '<span aria-hidden="true">←</span> P10001' in html
    assert 'P10003 <span aria-hidden="true">→</span>' in html


def test_a_company_with_one_product_has_no_navigation_and_only_its_progress(db):
    """UX-DR35: with a single product there is nothing to go to, so there is no
    navigation; a product to order soon still has its progress text; a single other
    product has no review block at all."""
    to_order = small_company(db, [("10001", (10, 10, 10), 0)], "9201")
    other = small_company(db, [("10001", (10, 10, 10), 100)], "9202")

    soon = review_of(page(to_order, "/produkter/10001/"))
    plain_one = page(other, "/produkter/10001/")

    assert soon["text"].endswith("produkt 1 av 1 som bør bestilles snart")
    assert soon["label"] is None
    assert soon["links"] == []
    assert review_of(plain_one) is None
    assert 'class="review"' not in plain_one
    assert 'class="neighbours"' not in plain_one


def test_the_progress_and_links_are_in_the_product_header_before_the_panels(db):
    """UX-DR10, UX-DR34, UX-DR35: they stand in the product header, after the meta line and
    before the decision panel."""
    company = order_soon_company(db)

    html = page(company, "/produkter/10002/")

    assert (
        html.index('class="product-meta"')
        < html.index('class="review"')
        < html.index('class="decide"')
    )


# The search.


def expected_groups(company, text):
    """The product numbers of each group that contain the text in their number or name,
    from the company's own products and the order of the core."""
    data = company_data.load_company_data(company)
    names = {p.product_number: p.name for p in data.product_list}
    needle = text.casefold()
    return [
        [
            number
            for number in numbers
            if needle in number.casefold() or needle in names[number].casefold()
        ]
        for numbers in (
            data.overview.order_soon,
            data.overview.without_forecast,
            data.overview.others,
        )
    ]


@pytest.mark.parametrize("text", ["iss", "ISS", "10012", "sand", "STRØ", "10", "kg"])
def test_a_search_shows_only_the_matching_products_in_their_groups_and_order(
    seeded_a, text
):
    """FR-24, UX-DR19: the number or any part of the name, without regard to case; the
    products stay in their groups and their order, and a group without a match is left out."""
    company, _ = seeded_a

    groups = groups_of(page(company, f"/produkter/?sok={text}"))

    expected = [numbers for numbers in expected_groups(company, text) if numbers]
    assert [[item[2] for item in items] for _, _, _, items in groups] == expected
    assert expected, "the search must find something for the test to mean anything"


def test_a_search_does_not_change_the_week_figures_the_summaries_or_the_count(seeded_a):
    """FR-2, UX-DR19, AD-2: the results and the week figures are the company's, so a search
    leaves the figures, the group summaries and the product count as they were."""
    company, everything = seeded_a

    found = page(company, "/produkter/?sok=iss")

    assert figures_of(found) == figures_of(everything)
    assert [heading for _, _, heading, _ in groups_of(found)] == [
        heading for key, _, heading, _ in groups_of(everything) if key == "order_soon"
    ]
    assert re.search(r"Produktoversikt <span>30 produkter</span>", found)


def test_the_search_keeps_the_typed_text_and_goes_to_the_overview(seeded_a):
    """UX-DR19: a plain GET form with the visible label «Søk i produktene» and the field
    «sok», which keeps what was typed (and escapes it), and works on Enter."""
    company, _ = seeded_a

    html = page(company, "/produkter/?sok=iss")
    escaped = page(company, "/produkter/?sok=%22%3E%3Cb%3E")

    assert (
        '<form class="search" method="get" action="/produkter/" role="search">' in html
    )
    assert '<label for="sok">Søk i produktene</label>' in html
    assert re.search(r'<input id="sok" type="search" name="sok" value="iss"', html)
    assert f'maxlength="{MAX_LENGTH}"' in html
    assert "<b>" not in escaped.split('name="sok"')[1].split(">", 1)[1][:20]
    assert 'value="&quot;&gt;&lt;b&gt;"' in escaped


@pytest.mark.parametrize("path", ["/produkter/?sok=zzzz", "/produkter/?sok=%20%20x%20"])
def test_a_search_without_a_match_says_so_and_links_to_all_products(seeded_a, path):
    """UX-DR19, UX-DR45, WCAG 4.1.3: «Ingen produkter passer søket.» with the link «Vis alle
    produkter» stands in the status region, no group is shown, and «Denne uken» is as
    before."""
    company, _ = seeded_a

    html = page(company, path)

    assert groups_of(html) == []
    assert (
        '<div class="search-status" role="status" data-search-status>'
        '<p class="no-match">Ingen produkter passer søket. '
        '<a href="/produkter/">Vis alle produkter</a></p></div>' in html
    )
    assert '<h1 id="t-week">Denne uken</h1>' in html


def test_the_status_region_is_always_in_the_page_never_hidden_and_empty_when_nothing_is_searched(
    seeded_a,
):
    """UX-DR19, UX-DR44, WCAG 4.1.3 (code review): the region of the message stays in the
    page and is never `hidden`, because a hidden live region may not be announced when it
    returns; it is empty while nothing is searched, and a template holds the sentence and
    the link for the script, which has no wording of its own. Story 4.2 adds the count of
    matches, which stands in the same region while a search has a match."""
    company, everything = seeded_a

    for html in (everything, page(company, "/produkter/?sok=iss")):
        assert "hidden" not in re.search(r"<div class=\"search-status\"[^>]*>", html)[0]
        assert (
            '<template data-no-match><p class="no-match">Ingen produkter passer søket. '
            '<a href="/produkter/">Vis alle produkter</a></p></template>' in html
        )
    assert (
        '<div class="search-status" role="status" data-search-status></div>'
        in everything
    )


def matching(company, text):
    """The products of the company whose number or name contains the text, by the rule of
    the specification and not by the code under test: without regard to case."""
    return [
        product
        for product in company_data.load_company_data(company).product_list
        if text.casefold() in product.product_number.casefold()
        or text.casefold() in product.name.casefold()
    ]


def status_region(html):
    """The inner HTML of the status region of the search."""
    return re.search(
        r'<div class="search-status" role="status" data-search-status>(.*?)</div>', html
    )[1]


def test_a_search_with_matches_says_how_many_products_match_in_the_status_region(
    seeded_a,
):
    """FR-24, UX-DR19, NFR-11, WCAG 4.1.3 (Story 4.2): while the search holds text and
    some products match, the status region says «[3] produkter passer søket.», with the
    number of the products that match, and the server renders it for `?sok=`."""
    company, _ = seeded_a
    expected = len(matching(company, "str"))
    assert expected == 3

    html = page(company, "/produkter/?sok=str")

    assert status_region(html) == (
        f'<p class="match-count" data-count="{expected}">'
        f"{expected} produkter passer søket.</p>"
    )
    assert expected == len(re.findall(r'<a class="p(?:card|row)[^>]*>', html)) - len(
        re.findall(r'<a class="p(?:card|row)[^>]*hidden', html)
    )


def test_a_search_with_one_match_uses_the_singular(seeded_a):
    """FR-24, UX-DR19, NFR-11 (Story 4.2): «1 produkt passer søket.» for one match."""
    company, _ = seeded_a
    assert len(matching(company, "10012")) == 1

    html = page(company, "/produkter/?sok=10012")

    assert status_region(html) == (
        '<p class="match-count" data-count="1">1 produkt passer søket.</p>'
    )


@pytest.mark.parametrize(
    "path", ["/produkter/", "/produkter/?sok=%20%20", "/produkter/?sok="]
)
def test_an_empty_search_leaves_the_status_region_empty(seeded_a, path):
    """UX-DR19 (Story 4.2): an empty search, and one of only blanks, says nothing."""
    company, _ = seeded_a

    assert status_region(page(company, path)) == ""


def test_a_search_without_a_match_gives_no_count(seeded_a):
    """UX-DR19 (Story 4.2): with no match the region holds the no-match sentence and its
    link, and no count."""
    company, _ = seeded_a

    html = status_region(page(company, "/produkter/?sok=zzzz"))

    assert "Ingen produkter passer søket." in html
    assert "passer søket" in html and "match-count" not in html


def test_the_script_gets_the_sentences_of_the_count_from_the_server(seeded_a):
    """AD-4, UX-DR19 (Story 4.2): the template for the script holds the singular as it
    stands and the plural as a pattern with one token; the script holds no wording of its
    own and the same token as the server."""
    _, everything = seeded_a
    script = app_js()

    assert (
        '<template data-match-count data-singular="1 produkt passer søket." '
        'data-plural="{count} produkter passer søket."><p class="match-count"></p>'
        "</template>" in everything
    )
    assert f'COUNT_TOKEN = "{product_list.COUNT_TOKEN}"' in script
    assert "passer søket" not in script
    assert product_list.match_count(3) == "3 produkter passer søket."
    assert product_list.match_count(1) == "1 produkt passer søket."


def test_a_search_keeps_every_product_in_the_page_and_hides_the_ones_that_do_not_match(
    seeded_a,
):
    """UX-DR19, FR-2 (code review, decision A): so that the script can broaden the list
    again, the server keeps all of the company's products in the page and marks the
    non-matching ones `hidden`, and a group with no match too; nothing is hidden without a
    search, the matching products are as before, and the company's own products only."""
    company, everything = seeded_a
    names = [item[2] for _, _, _, items in groups_of(everything) for item in items]

    html = page(company, "/produkter/?sok=iss")

    assert len(re.findall(r'<a class="p(?:card|row)', html)) == len(names) == 30
    hidden = re.findall(r'<a class="p(?:card|row)[^>]*\shidden>', html)
    assert len(hidden) == 29
    assert len(re.findall(r'<section class="group"[^>]* hidden>', html)) == 2
    assert "hidden" not in "".join(
        re.findall(r'<a class="p(?:card|row)[^>]*>', everything)
    )
    assert [item[2] for _, _, _, items in groups_of(html) for item in items] == [
        "10007"
    ]


@pytest.mark.parametrize(
    "path", ["/produkter/", "/produkter/?sok=", "/produkter/?sok=%20"]
)
def test_an_empty_or_blank_search_shows_the_whole_list(seeded_a, path):
    """UX-DR19 (decision 5): no text means no filter, and spaces alone are no text."""
    company, everything = seeded_a

    assert groups_of(page(company, path)) == groups_of(everything)


def test_a_search_never_shows_another_companys_product(two_companies):
    """FR-2, AD-2, SM-4: company A searching for a name or a number that only B has finds
    nothing, B's own name is never in the page, and the same search as B finds B's."""
    a, b = two_companies

    for text in ("Rive", "20001", "Spade", "8482"):
        html = page(a.company, f"/produkter/?sok={text}")
        assert groups_of(html) == [], text
        assert "Rive fra B" not in html and "Spade fra B" not in html

    found = groups_of(page(b.company, "/produkter/?sok=rive"))
    assert [[item[2] for item in items] for _, _, _, items in found] == [["20001"]]
    shared = groups_of(page(a.company, "/produkter/?sok=10001"))
    first = next(item for _, _, _, items in shared for item in items)
    assert plain(first[5]).startswith("Hammer fra A")


def test_the_search_form_is_on_the_product_screen_and_goes_to_the_overview(
    two_companies,
):
    """UX-DR19: from a product screen the form still goes to `/produkter/?sok=`, and it has
    the same label."""
    a, _ = two_companies

    html = page(a.company, "/produkter/10002/")

    assert (
        '<form class="search" method="get" action="/produkter/" role="search">' in html
    )
    assert '<label for="sok">Søk i produktene</label>' in html


def test_the_previous_and_next_links_ignore_the_search(db):
    """UX-DR19, UX-DR35: a search on the address of a product screen changes neither the
    list's links nor the previous and next product."""
    company = order_soon_company(db)

    with_search = page(company, "/produkter/10003/?sok=zzz")
    without = page(company, "/produkter/10003/")

    assert review_of(with_search) == review_of(without)
    assert review_of(with_search)["links"] == [
        ("10002", "← P10002"),
        ("10004", "P10004 →"),
    ]
    assert groups_of(with_search) == groups_of(without)


# The keyboard hint and the order of Tab.


def test_the_list_ends_with_the_keyboard_hint(seeded_a):
    """UX-DR7, UX-DR36: after the last group, «↑ ↓ forrige og neste produkt · Enter åpner
    produktet» with the keys as `kbd`."""
    _, html = seeded_a

    hint = '<p class="keys"><kbd>↑</kbd> <kbd>↓</kbd> forrige og neste produkt · <kbd>Enter</kbd> åpner produktet</p>'
    assert hint in html
    assert html.index(hint) > html.rindex('<section class="group"')
    assert html.index(hint) < html.index('<main class="detail"')


def test_the_hint_is_not_shown_without_products(db):
    """UX-DR36, FR-24: a list with no product has no keyboard to explain."""
    company = Company.objects.create(customer_number="9103", name="Tom")

    assert 'class="keys"' not in page(company)


def test_the_product_screen_keeps_the_order_header_settings_list_product(seeded_a):
    """UX-DR43, NFR-11: on the product screen the skip link comes first, then the header,
    the settings bar, the list and the product, with no tab stop set by hand."""
    company, _ = seeded_a

    html = page(company, "/produkter/10012/")

    positions = [
        html.index('class="skip-link"'),
        html.index('<header class="app-header">'),
        html.index('class="settings-bar"'),
        html.index("data-product-list"),
        html.index('<main class="detail" id="valgt-produkt"'),
    ]
    assert positions == sorted(positions)
    assert not TOUCH_FREE.search(html)


# The loader and the routes.


def count_queries(client, path):
    with CaptureQueriesContext(connection) as queries:
        assert client.get(path).status_code == 200
    return len(queries)


def test_the_overview_makes_the_same_number_of_queries_for_50_products_of_104_weeks(db):
    """AD-2, NFR-8: the overview, with and without a search, makes the same number of
    queries for three products as for fifty of 104 weeks: the 2 of the login and the 4 of
    the loader."""
    units = tuple(10 + n % 7 for n in range(104))
    counts = []
    for name, products in (("Liten", 3), ("Stor", 50)):
        company = Company.objects.create(customer_number=name, name=name)
        for number in range(products):
            add_product(company, f"{10000 + number}", units, stock=number)
        client = Client()
        client.force_login(company)
        counts.append(
            (
                count_queries(client, "/produkter/"),
                count_queries(client, "/produkter/?sok=P1000"),
            )
        )

    assert counts[0] == counts[1]
    assert counts[0][0] == counts[0][1] <= 6


def test_a_visitor_without_a_login_goes_to_the_login_page_from_the_search(client, db):
    """FR-1, FR-2: a search address without a login goes to Innlogging, and a POST is
    refused as before."""
    response = client.get("/produkter/?sok=iss")

    assert response.status_code == 302
    assert response["Location"] == "/"
    assert Client().post("/produkter/?sok=x").status_code in (302, 405)


# The hooks of Innstillinger, which the overview and the product screen do not have.
SETTINGS_HOOKS = {
    "data-settings-form",
    "data-method-choice",
    "data-used-by",
    "data-method-status",
}
# The hooks of the unusual-weeks switch, which only the product screen has (Story 3.3).
SWITCH_HOOKS = {"data-unusual-switch", "data-switch-box", "data-switch-save"}
# The hooks of the chart, which only the product screen has: the frame and the scroll hint
# (Improvement 2, G3). The frame was exempt before; it is now checked like the hint.
CHART_HOOKS = {"data-chart-frame", "data-chart-hint"}


@pytest.mark.parametrize("path", ["/produkter/", "/produkter/10012/"])
def test_every_hook_that_the_script_finds_is_on_the_rendered_page(seeded_a, path):
    """AD-11, UX-DR19, UX-DR36 (code review): the `node` test gives the script a fake
    document, so it cannot show that the real page has what the script looks for: the list,
    the search field, the status region with its template, the groups, and a card and a row
    with their titles. Without one of them the script does nothing and no other test fails."""
    company, _ = seeded_a

    html = page(company, path)

    assert '<nav class="list" aria-label="Produkter" data-product-list>' in html
    assert re.search(r'<input id="sok"[^>]* data-product-search>', html)
    assert "data-search-status" in html
    assert "<template data-no-match>" in html
    assert '<section class="group"' in html
    assert re.search(
        r'<a class="pcard[^"]*" href="/produkter/\d+/"[^>]*>\s*<span class="nm">', html
    )
    assert re.search(
        r'<a class="prow" href="/produkter/\d+/"[^>]*>\s*<span class="nm">', html
    )
    source = app_js()
    for hook in re.findall(r"\[(data-[a-z-]+)\]", source):
        # The chart hooks are on the product screen only, and the settings hooks are on
        # Innstillinger (test_settings_page.py). The switch hooks are on the product screen
        # only, where they must all be.
        if hook in SWITCH_HOOKS:
            assert (hook in html) == (path != "/produkter/"), hook
        elif hook in CHART_HOOKS:
            # The chart hooks are on the product screen only, and only when the product has
            # sales weeks (the seeded product 10012 has).
            assert (hook in html) == (path != "/produkter/"), hook
        elif hook not in SETTINGS_HOOKS:
            assert hook in html, hook


def test_the_week_texts_are_written_by_the_explanation_module_only():
    """AD-4: the templates hold no figure label, no progress text and no no-match text of
    their own, so a change of wording is one change in `explanation/week.py`."""
    templates = (
        Path(__file__).resolve().parents[1] / "src" / "web" / "templates" / "web"
    )
    placed = "".join(
        (templates / name).read_text(encoding="utf-8")
        for name in (
            "_week.html",
            "_review.html",
            "_product_list.html",
            "products.html",
        )
    )
    for text in (
        "bør bestilles snart",
        "enheter foreslått",
        "uten prognose",
        "med varsel",
        "Gå gjennom produktene:",
        "Ingen produkter passer",
        "Vis alle produkter",
        "Søk i produktene",
        "Slik leser du",
        "Start med",
    ):
        assert text not in placed, text
    script = app_js()
    for text in ("Ingen produkter passer", "Vis alle produkter", "Søk i produktene"):
        assert text not in script, text
    assert week.TITLE == "Denne uken"
