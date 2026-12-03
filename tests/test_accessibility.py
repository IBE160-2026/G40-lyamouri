"""The accessibility floor of every page kind, read from the HTML (Story 4.2).

NFR-11, NFR-6, NFR-5, FR-21, FR-24, UX-DR25, UX-DR37, UX-DR38, UX-DR44, UX-DR45; WCAG 2.2 SC
1.1.1, 1.3.1, 2.4.1, 2.4.2, 2.4.3, 2.5.3, 3.1.1, 3.3.1, 4.1.2 and 4.1.3. A page is read with a
small parser of the standard library, and a rule is checked on every page kind of both test
companies: the login page, the overview (also with a search), the product screens, Innstillinger
(also refused), the page after a saved change and the error pages. The tests read the HTML only;
what a screen reader says and where focus lands are checked in the manual round (QA log).
Nothing here depends on the clock or on random input, and a page is read through its own parts,
so the random parts (the CSRF token, the file times) never decide a result.
"""

import re
from html.parser import HTMLParser

import pytest
from django.template.loader import render_to_string
from django.test import Client
from settings_variants import case
from test_app_shell import PAGES
from test_company_data import add_product
from test_settings_confirmation import SCOPE, form_for

from explanation import settings_form as form_texts
from explanation import unusual_switch as switch_texts
from web.models import Company, CompanySettings

VOID = {"input", "br", "img", "meta", "link", "hr", "area", "base", "col", "source"}
# The types of input that need no label of their own: they send a value or are not shown.
NO_LABEL = {"hidden", "submit", "button", "reset", "image"}
FIELDS = {"input", "select", "textarea"}
FOCUSABLE = {"a", "button", "input", "select", "textarea", "summary"}
# Lists that the stylesheet strips of their markers; Safari with VoiceOver then no longer
# calls them lists unless they say so (NFR-11).
STRIPPED_LISTS = {"path", "key", "warnings", "legend"}
# The product screens read: the three of Testbedrift A that the README names (a label of
# «lav», a quiet product and the demo product with the switch) and the two of Testbedrift B.
PRODUCTS = {"A": ("10040", "10012", "10025"), "B": ("20005", "20002")}
COMPANIES = {"A": "1001", "B": "1002"}


class Page(HTMLParser):
    """What the accessibility rules read from a page. The content of a `template` is not part
    of the page, so it is left out."""

    def __init__(self, html):
        super().__init__(convert_charrefs=True)
        self.lang = None
        self.title = ""
        self.elements = []  # (tag, attrs, text) in document order; text is read when it closes
        self.ids = []
        self.labels_for = set()  # the ids that a <label for> names
        self.wrapped = set()  # the indexes of the fields inside a <label>
        self.texts = {}  # id -> the text of the element with that id
        self._stack = []  # [index, tag, hidden]
        self._buffers = {}
        self._template = 0
        self._hidden = 0
        self._in_title = False
        self.feed(html)

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "template":
            self._template += 1
            return
        if self._template:
            return
        if tag == "html":
            self.lang = attrs.get("lang")
        if tag == "title":
            self._in_title = True
        index = len(self.elements)
        self.elements.append((tag, attrs, ""))
        if "id" in attrs:
            self.ids.append(attrs["id"])
        if tag == "label" and "for" in attrs:
            self.labels_for.add(attrs["for"])
        if tag in FIELDS and any(entry[1] == "label" for entry in self._stack):
            self.wrapped.add(index)
        hidden = attrs.get("aria-hidden") == "true" or "hidden" in attrs
        if tag not in VOID:
            self._stack.append((index, tag, hidden))
            self._buffers[index] = []
            if hidden:
                self._hidden += 1

    def handle_endtag(self, tag):
        if tag == "template":
            self._template -= 1
            return
        if self._template:
            return
        if tag == "title":
            self._in_title = False
        if tag in VOID:
            return
        if tag not in [entry[1] for entry in self._stack]:
            return
        while self._stack:
            index, open_tag, hidden = self._stack.pop()
            text = " ".join("".join(self._buffers.pop(index)).split())
            element = self.elements[index]
            self.elements[index] = (element[0], element[1], text)
            if "id" in element[1]:
                self.texts[element[1]["id"]] = text
            if hidden:
                self._hidden -= 1
            if open_tag == tag:
                break

    def handle_data(self, data):
        if self._template:
            return
        if self._in_title:
            self.title += data
        if not self._hidden:
            for index, _, _ in self._stack:
                self._buffers[index].append(data)

    def tagged(self, tag, **wanted):
        """The (attrs, text) of every element with this tag and these attributes."""
        return [
            (attrs, text)
            for name, attrs, text in self.elements
            if name == tag and all(attrs.get(k) == v for k, v in wanted.items())
        ]

    def having(self, tag, attribute):
        """The (attrs, text) of every element with this tag that has this attribute."""
        return [
            (attrs, text)
            for name, attrs, text in self.elements
            if name == tag and attribute in attrs
        ]

    def first_focusable(self):
        for tag, attrs, _ in self.elements:
            if "hidden" in attrs or attrs.get("type") == "hidden":
                continue
            if tag in FOCUSABLE and not (tag == "a" and "href" not in attrs):
                return tag, attrs
            if attrs.get("tabindex") == "0":
                return tag, attrs
        return None


@pytest.fixture
def clients(seeded):
    """A logged-in client for each of the two test companies, and the companies."""
    companies = {
        key: Company.objects.get(customer_number=number)
        for key, number in COMPANIES.items()
    }
    result = {}
    for key, company in companies.items():
        client = Client()
        client.force_login(company)
        result[key] = client
    return result, companies


TEMPLATE = re.compile(r"<template.*?</template>", re.DOTALL)


def raw_count(html, pattern):
    """How many times a regular expression matches the HTML of a page outside its
    `template` elements: a count made without the parser of the tests, so a test can check
    that the parser saw every element that the HTML holds."""
    return len(re.findall(pattern, TEMPLATE.sub("", html)))


def read(client, path):
    response = client.get(path)
    assert response.status_code == 200, path
    return response.content.decode()


def refused(client):
    """Innstillinger after a refusal of two fields, as a browser shows it."""
    data = form_for(case("E1"), next_page="/produkter/")
    data["window"] = "99"
    data["safety_margin"] = "500"
    response = client.post("/innstillinger/", data)
    assert response.status_code == 200
    return response.content.decode()


def saved(client, path):
    """The page that a saved settings change returns to, with its confirmation."""
    data = form_for(case("E4"), next_page=path)
    data["safety_margin"] = "50"
    response = client.post("/innstillinger/", data, follow=True)
    assert response.status_code == 200
    return response.content.decode()


def every_page(clients):
    """(name, html, kind) of every page kind of both companies. `kind` says which page it is:
    `login`, `overview`, `product`, `settings` or `error`."""
    by_key, _ = clients
    pages = [("login", Client().get("/").content.decode(), "login")]
    for key, client in by_key.items():
        pages += [
            (f"{key} overview", read(client, "/produkter/"), "overview"),
            (f"{key} search match", read(client, "/produkter/?sok=str"), "overview"),
            (f"{key} search none", read(client, "/produkter/?sok=zzzz"), "overview"),
            (f"{key} settings", read(client, "/innstillinger/"), "settings"),
            (f"{key} settings refused", refused(client), "settings"),
        ]
        pages += [
            (f"{key} {number}", read(client, f"/produkter/{number}/"), "product")
            for number in PRODUCTS[key]
        ]
    demo = PRODUCTS["A"][2]
    pages += [
        ("A saved on a product", saved(by_key["A"], f"/produkter/{demo}/"), "product"),
        ("B saved on the overview", saved(by_key["B"], "/produkter/"), "overview"),
        ("not found", by_key["A"].get("/finnes-ikke/").content.decode(), "error"),
    ]
    pages += [
        (name, render_to_string(name), "error") for name in PAGES if "login" not in name
    ]
    return pages


@pytest.fixture
def pages(clients):
    return every_page(clients)


def test_every_page_kind_is_read(pages):
    """NFR-11, UX-DR45 (Story 4.2): the rules below run on the login page, the overview with
    and without a search, the product screens of both companies, Innstillinger with and
    without a refusal, the page after a saved change and every error page."""
    kinds = {kind for _, _, kind in pages}
    names = [name for name, _, _ in pages]

    assert kinds == {"login", "overview", "product", "settings", "error"}
    assert len(names) == len(set(names))
    # The pages that `every_page` has to build, counted from what it is given.
    expected = (
        1  # the login page
        + 5 * len(COMPANIES)  # the overview three ways, Innstillinger two ways
        + sum(len(numbers) for numbers in PRODUCTS.values())
        + 3  # the two saved pages and the not-found page
        + len([name for name in PAGES if "login" not in name])
    )
    assert len(pages) == expected


def test_every_page_is_norwegian_has_one_h1_and_a_title(pages):
    """NFR-11, NFR-5, WCAG 2.2 SC 3.1.1, 2.4.2, 1.3.1 (Story 4.2): `lang="nb"`, a page title
    and exactly one h1 on every page kind."""
    for name, html, _ in pages:
        page = Page(html)

        assert page.lang == "nb", name
        assert page.title.strip(), name
        assert len(page.tagged("h1")) == 1, name
        assert page.tagged("h1")[0][1], name


def test_every_field_has_a_label(pages):
    """NFR-11, UX-DR38, WCAG 2.2 SC 1.3.1 and 4.1.2 (Story 4.2): every input that is shown
    has a visible label (a `label` that names it or wraps it) or a name of its own."""
    fields = 0
    for name, html, _ in pages:
        page = Page(html)
        for index, (tag, attrs, _) in enumerate(page.elements):
            if tag not in FIELDS or attrs.get("type") in NO_LABEL:
                continue
            fields += 1
            labelled = (
                attrs.get("id") in page.labels_for
                or index in page.wrapped
                or attrs.get("aria-label")
                or attrs.get("aria-labelledby")
            )
            assert labelled, (name, tag, attrs)
    # The parser saw every field that the HTML holds (an input of another type than the
    # ones that need no label, a select or a textarea).
    assert fields == sum(
        raw_count(html, r"<(?:select|textarea)\b")
        + raw_count(
            html,
            rf'<input\b(?![^>]*\btype="(?:{"|".join(sorted(NO_LABEL))})")',
        )
        for _, html, _ in pages
    )


def test_every_aria_reference_names_an_element_of_the_page(pages):
    """NFR-11, WCAG 2.2 SC 1.3.1 and 4.1.2 (Story 4.2): every id in an `aria-labelledby`,
    `aria-describedby` or `aria-controls`, and the target of the skip link, exists."""
    references = 0
    for name, html, _ in pages:
        page = Page(html)
        for tag, attrs, _ in page.elements:
            for attribute in ("aria-labelledby", "aria-describedby", "aria-controls"):
                for token in attrs.get(attribute, "").split():
                    references += 1
                    assert token in page.ids, (name, tag, attribute, token)
            if "skip-link" in attrs.get("class", "").split():
                assert attrs["href"].removeprefix("#") in page.ids, name
    assert references == sum(
        len(value.split())
        for _, html, _ in pages
        for value in re.findall(
            r'aria-(?:labelledby|describedby|controls)="([^"]*)"',
            TEMPLATE.sub("", html),
        )
    )


def test_ids_are_unique_on_every_page(pages):
    """NFR-11, WCAG 2.2 SC 4.1.2 (Story 4.2): no id is used twice on a page."""
    for name, html, _ in pages:
        ids = Page(html).ids

        assert len(ids) == len(set(ids)), (
            name,
            sorted(i for i in ids if ids.count(i) > 1),
        )


def test_every_link_and_button_has_a_name(pages):
    """NFR-11, UX-DR44, WCAG 2.2 SC 2.4.4 and 4.1.2 (Story 4.2): a link with an address, a
    button and a summary have text, or a name of their own; the text of a hidden decoration
    does not count."""
    named = 0
    for name, html, _ in pages:
        page = Page(html)
        for tag, attrs, text in page.elements:
            if "hidden" in attrs:
                continue
            if tag == "a" and "href" in attrs or tag in {"button", "summary"}:
                named += 1
                assert text or attrs.get("aria-label"), (name, tag, attrs)
            if tag == "input" and attrs.get("type") in {"submit", "button"}:
                assert attrs.get("value"), (name, attrs)
    assert named == sum(
        1
        for _, html, _ in pages
        for tag, attrs in re.findall(
            r"<(a|button|summary)\b([^>]*)>", TEMPLATE.sub("", html)
        )
        if not re.search(r"\bhidden\b", attrs)
        and (tag != "a" or " href=" in f" {attrs}")
    )


def test_no_page_has_a_positive_tabindex(pages):
    """NFR-11, UX-DR44, WCAG 2.2 SC 2.4.3 (Story 4.2): the keyboard order is the order of the
    HTML; no element has a tabindex above 0."""
    for name, html, _ in pages:
        for tag, attrs, _ in Page(html).elements:
            if "tabindex" in attrs:
                assert int(attrs["tabindex"]) <= 0, (name, tag)


def test_the_skip_link_is_first_on_the_overview_and_the_product_screen(pages):
    """NFR-11, UX-DR44, WCAG 2.2 SC 2.4.1 (Story 4.2): the first element that can take
    focus on the overview of a company with products and on a product screen is the skip
    link, and it leads to the `main` of the page."""
    checked = 0
    for name, html, kind in pages:
        if kind not in {"overview", "product"}:
            continue
        page = Page(html)
        tag, attrs = page.first_focusable()
        checked += 1

        assert tag == "a" and "skip-link" in attrs["class"].split(), name
        target = attrs["href"].removeprefix("#")
        assert [t for t, a, _ in page.elements if a.get("id") == target] == ["main"], (
            name
        )
    assert checked == len(
        [1 for _, _, kind in pages if kind in {"overview", "product"}]
    )
    assert checked == sum(
        raw_count(html, r'<a class="skip-link"') for _, html, _ in pages
    )


def test_the_status_and_alert_roles_are_where_the_design_puts_them(pages):
    """NFR-11, UX-DR37, UX-DR38, UX-DR19, WCAG 2.2 SC 3.3.1 and 4.1.3 (Story 4.2): the
    confirmation is a status, a refusal on Innstillinger is an alert that the field it
    concerns names in `aria-describedby`, the region of the search is a status on every page
    that has products, and the region for the method is a status that is empty on load."""
    confirmations = alerts = 0
    for name, html, kind in pages:
        page = Page(html)
        for attrs, _ in page.tagged("div", **{"class": "confirmation"}):
            confirmations += 1
            assert attrs.get("role") == "status", name
            assert "aria-live" not in attrs and "tabindex" not in attrs, name
        for _, attrs, _ in page.elements:
            if "error-message" in attrs.get("class", "").split():
                alerts += 1
                assert attrs.get("role") == "alert", name
                described = [
                    a
                    for _, a, _ in page.elements
                    if attrs["id"] in a.get("aria-describedby", "").split()
                ]
                assert described, (name, attrs["id"])
        if kind in {"overview", "product"}:
            regions = page.tagged("div", **{"class": "search-status"})
            assert [a.get("role") for a, _ in regions] == ["status"], name
            assert "hidden" not in regions[0][0], name
        if kind == "settings":
            (region,) = page.having("div", "data-method-status")
            assert region[0]["role"] == "status" and region[1] == "", name
    assert confirmations == sum(
        raw_count(html, r'<div class="confirmation"') for _, html, _ in pages
    )
    assert confirmations == len([1 for name, _, _ in pages if "saved" in name])
    assert alerts == sum(
        raw_count(html, r'class="error-message"') for _, html, _ in pages
    )
    assert alerts > 0


def test_the_lists_that_have_no_markers_say_that_they_are_lists(pages):
    """NFR-11, WCAG 2.2 SC 1.3.1 (Story 4.2): a list whose markers the stylesheet removes
    (the confirmation lines, the week path, the legend of the labels, the warnings and the
    legend of the chart) has `role="list"`, so VoiceOver in Safari still calls it a list."""
    found = set()
    for name, html, _ in pages:
        page = Page(html)
        for tag, attrs, _ in page.elements:
            classes = set(attrs.get("class", "").split())
            if tag in {"ul", "ol"} and classes & STRIPPED_LISTS:
                found |= classes & STRIPPED_LISTS
                assert attrs.get("role") == "list", (name, classes)
    assert found == STRIPPED_LISTS
    # The confirmation's lines are the fifth: its list has no class, so it is found by its
    # place in the confirmation.
    saved_page = next(h for n, h, _ in pages if n == "A saved on a product")
    assert re.search(
        r'<div class="confirmation" role="status">\s*<p>.*?</p>\s*<ul role="list">',
        saved_page,
        re.DOTALL,
    )


@pytest.mark.parametrize("included", [True, False])
def test_the_switch_has_a_static_name_and_the_action_and_scope_as_its_description(
    clients, included
):
    """NFR-11, UX-DR25, FR-21, WCAG 2.2 SC 2.5.3 and 4.1.2 (Story 4.2): the switch is a
    checkbox with `role="switch"` whose name is «Uvanlige uker» in both states, contained
    in the visible text, and which never equals the state sentence; the action and the scope
    are its description, which does not repeat the name (VoiceOver said «Uvanlige uker»
    twice when the state sentence was part of it), and the checked state is the native one."""
    by_key, companies = clients
    CompanySettings.objects.update_or_create(
        company=companies["A"], defaults={"unusual_weeks_included": included}
    )
    texts = switch_texts.switch_texts(included)

    page = Page(read(by_key["A"], "/produkter/10025/"))
    (switch,) = [a for a, _ in page.tagged("input", role="switch")]

    assert switch["type"] == "checkbox"
    assert ("checked" in switch) is included
    assert switch["aria-label"] == "Uvanlige uker" == form_texts.UNUSUAL_LABEL
    assert "aria-labelledby" not in switch
    assert switch["aria-label"] != texts.state
    described = [page.texts[token] for token in switch["aria-describedby"].split()]
    assert described == [texts.action, texts.scope]
    assert not any(switch["aria-label"] in text for text in described)
    assert page.texts["switch-state"] == texts.state, "the sentence stays on screen"
    assert texts.scope == SCOPE
    (label,) = page.tagged("label", **{"class": "switch"})
    assert switch["aria-label"] in label[1]


def test_the_chart_has_a_text_alternative_and_a_table(clients):
    """NFR-11, FR-15, UX-DR27, WCAG 2.2 SC 1.1.1 and 1.4.1 (Story 4.2): the chart is an image
    with a title and a description that exist and say something, its frame is a labelled
    region that can be scrolled with the keyboard, and the same numbers stand in a table
    with column and row headers."""
    by_key, _ = clients
    for key, numbers in PRODUCTS.items():
        for number in numbers:
            page = Page(read(by_key[key], f"/produkter/{number}/"))
            (chart,) = [a for a, _ in page.tagged("svg", role="img")]
            names = chart["aria-labelledby"].split()

            assert [page.texts[token] for token in names] and all(
                page.texts[token] for token in names
            ), (key, number)
            (frame,) = [a for a, _ in page.having("div", "data-chart-frame")]
            assert frame["role"] == "region" and frame["aria-label"], (key, number)
            assert frame["tabindex"] == "0"
            tables = [
                element
                for element in page.elements
                if element[0] == "table" and "allweeks" in element[1].get("class", "")
            ]
            assert len(tables) == 1, (key, number)
            headers = page.tagged("th", scope="col")
            assert {text for _, text in headers} >= {"Uke", "Solgt", "Status"}


def test_a_product_without_sales_weeks_has_text_instead_of_a_chart(db):
    """NFR-11, FR-15 (Story 4.2): where there is no chart the text that takes its place is
    the alternative, and the switch is still there with its name."""
    company = Company.objects.create(customer_number="9400", name="Uten salg")
    add_product(company, "40001", [])
    client = Client()
    client.force_login(company)

    page = Page(read(client, "/produkter/40001/"))

    assert not page.tagged("svg", role="img")
    assert page.tagged("input", role="switch")
    assert page.tagged("h2")


def test_the_confirmation_is_the_first_thing_in_the_product_area(pages):
    """NFR-11, FR-21, UX-DR37, WCAG 2.2 SC 2.4.3 (Story 4.2): after a saved change the
    confirmation stands first in the `main`, before the heading, so that focus moved to it by
    the script lands at the start of the area, and a page that shows it once shows no
    confirmation again."""
    for name in ("A saved on a product", "B saved on the overview"):
        html = next(h for n, h, _ in pages if n == name)
        main = re.search(r'<main[^>]*>\s*<div class="confirmation"', html)

        assert main, name
    for name, html, _ in pages:
        if "saved" not in name:
            assert 'class="confirmation"' not in html, name
