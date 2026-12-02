"""The unusual-weeks switch below the chart, through the web application (Story 3.3).

FR-16, FR-21, FR-25, NFR-6, NFR-10, NFR-11, AD-7, AD-10, AD-11, UX-DR25, D-5. The switch is
used as a browser uses it: the page is read, the form is posted with the state the box is in
and the page it returns to is read. The values of the demo product built from E8 are those of
the reference spreadsheet (AD-17); the texts are those of the explanation module that words
them, so a change of wording is not a change of a test.
"""

import html as html_module
import re

import pytest
from django.test import Client
from settings_variants import case, line
from test_app_shell import TOUCH, css_rules, rule, split_selectors
from test_company_data import add_product
from test_settings_confirmation import SCOPE, confirmation_of, logged_in

from explanation import settings_form as form_texts
from explanation import unusual_switch as switch_texts
from explanation import worksheet as worksheet_texts
from forecasting import settings as defaults
from forecasting import settings_change as change
from web import company_data
from web.models import Company, CompanySettings

URL = "/innstillinger/uvanlige-uker/"
DEMO = "10025"
DEMO_URL = f"/produkter/{DEMO}/"
# Strøsand 25 kg: week 42 lies outside the window of 3 weeks, so the setting changes nothing.
QUIET_URL = "/produkter/10012/"
INCLUDED, EXCLUDED = form_texts.INCLUDED, form_texts.EXCLUDED
FORM = re.compile(
    r'<form class="unusual-switch"[^>]*data-unusual-switch>(?P<form>.*?)</form>',
    re.DOTALL,
)
E8_BEFORE, E8_AFTER = case("E8 (included)"), case("E8 (excluded)")


@pytest.fixture
def company_a(seeded):
    return Company.objects.get(customer_number="1001")


def read(client, path):
    response = client.get(path)
    assert response.status_code == 200
    return response


def switch_of(response):
    """The switch form of a page: its action, its hidden fields, its box and its button."""
    page = response.content.decode()
    assert page.count("data-unusual-switch") == 1, "one switch on the page"
    (found,) = FORM.finditer(page)
    form = found["form"]
    tag = re.search(r"<form[^>]*>", found.group(0))[0]
    box = re.search(r'<input class="switch-input"[^>]*>', form)[0]
    return {
        "action": re.search(r'action="([^"]*)"', tag)[1],
        "method": re.search(r'method="([^"]*)"', tag)[1],
        "csrf": 'name="csrfmiddlewaretoken"' in form,
        "next": html_module.unescape(
            re.search(r'<input type="hidden" name="next" value="([^"]*)"', form)[1]
        ),
        "hidden": re.findall(
            r'<input type="hidden" name="unusual_weeks" value="([^"]*)"', form
        ),
        "box": box,
        "checked": " checked" in box,
        "text": html_module.unescape(
            re.sub(
                r"<[^>]+>",
                " ",
                re.search(r'<span class="switch-text">.*?</label>', form, re.DOTALL)[0],
            )
        ),
        "button": re.search(r"<button[^>]*data-switch-save[^>]*>(.*?)</button>", form)[
            0
        ],
        "form": form,
    }


def toggle(client, response, wanted):
    """What a browser posts when the box is put in the state `wanted` («included» or
    «excluded»): the hidden fields and, when the box is checked, the box after them."""
    current = switch_of(response)
    values = list(current["hidden"]) + ([INCLUDED] if wanted == INCLUDED else [])
    return client.post(
        URL,
        {"next": current["next"], "unusual_weeks": values},
        follow=True,
    )


def set_settings(company, **values):
    """The company's settings row with these values (a seeded company already has one)."""
    CompanySettings.objects.update_or_create(company=company, defaults=values)


def setting_of(company):
    return CompanySettings.objects.get(company=company).unusual_weeks_included


# --- the markup (UX-DR25, NFR-11) ---------------------------------------------------------


def test_the_switch_stands_after_the_legend_in_a_post_form_with_a_real_checkbox(
    company_a,
):
    """UX-DR25, AD-10, NFR-11: a POST form to its own address with CSRF protection, a real
    checkbox with role="switch", the way back as a hidden field, the state in bold, what
    switching does and the scope sentence, after the legend and before the note."""
    client = logged_in(company_a)

    response = read(client, DEMO_URL)
    found = switch_of(response)
    page = response.content.decode()

    assert found["action"] == URL
    assert found["method"] == "post"
    assert found["csrf"]
    assert found["next"] == DEMO_URL
    assert found["hidden"] == [EXCLUDED]
    assert 'type="checkbox"' in found["box"]
    assert 'role="switch"' in found["box"]
    assert 'autocomplete="off"' in found["box"]
    assert found["checked"]
    included = switch_texts.switch_texts(True)
    assert re.search(
        rf'<b id="switch-state">{re.escape(included.state)}</b>', found["form"]
    )
    for text in (included.state, included.action, SCOPE):
        assert text in found["text"]
    assert page.index('class="legend"') < page.index("data-unusual-switch")
    assert page.index("data-unusual-switch") < page.index('<p class="fine">')


def test_the_hidden_field_comes_before_the_box_so_the_box_decides(company_a):
    """NFR-10: a browser sends nothing for a clear box, so the hidden field gives «excluded»
    and the checked box, later in the form, gives «included» (the last value wins)."""
    form = switch_of(read(logged_in(company_a), DEMO_URL))["form"]

    assert form.index('type="hidden" name="unusual_weeks"') < form.index(
        'class="switch-input"'
    )


def test_the_excluded_state_mirrors_the_included_one(company_a):
    """UX-DR25: with the unusual weeks left out the box is clear and the text mirrors the
    wording of the included state: «Uvanlige uker holdes utenfor.» and «Slå på for å ta dem
    med.», and the scope sentence."""
    set_settings(company_a, unusual_weeks_included=False)

    found = switch_of(read(logged_in(company_a), DEMO_URL))

    assert not found["checked"]
    excluded = switch_texts.switch_texts(False)
    assert excluded.state == "Uvanlige uker holdes utenfor."
    assert excluded.action == "Slå på for å ta dem med."
    for text in (excluded.state, excluded.action, SCOPE):
        assert text in found["text"]


def test_the_included_state_says_what_the_catalogue_says():
    """UX-DR25: the wording of the included state is the catalogue's and the epic's."""
    included = switch_texts.switch_texts(True)

    assert included.state == "Uvanlige uker tas med."
    assert included.action == "Slå av for å holde dem utenfor."
    assert included.scope == SCOPE
    assert included.save == "Lagre"


def test_without_the_script_the_button_lagre_is_there_and_not_hidden(company_a):
    """D-5, AD-11: the page holds the small secondary button «Lagre» next to the switch, not
    hidden, so a browser without the script can send the change; app.js is what hides it."""
    found = switch_of(read(logged_in(company_a), DEMO_URL))

    assert 'type="submit"' in found["button"]
    assert "button-secondary" in found["button"]
    assert "button-small" in found["button"]
    assert "hidden" not in found["button"]
    assert ">Lagre<" in found["button"]


def test_the_switch_has_a_static_name_and_is_described_by_the_rest(company_a):
    """NFR-11, WCAG 2.2 SC 4.1.2 and 2.5.3 (Story 4.2): the name of the switch is the static
    label «Uvanlige uker», the same in both states and contained in the visible text, so it
    cannot contradict the checked state; the state sentence, what switching does and the
    scope sentence describe it; the track is decoration and is hidden from a screen reader."""
    client = logged_in(company_a)

    for included in (True, False):
        set_settings(company_a, unusual_weeks_included=included)
        found = switch_of(read(client, DEMO_URL))
        texts = switch_texts.switch_texts(included)

        assert 'aria-label="Uvanlige uker"' in found["box"]
        assert "aria-labelledby" not in found["box"]
        assert texts.name == form_texts.UNUSUAL_LABEL == "Uvanlige uker"
        assert texts.name != texts.state
        assert texts.name in found["text"]
        assert 'aria-describedby="switch-action switch-scope"' in found["box"]
        # The state sentence is shown, but not part of the description (it begins with the name).
        assert "switch-state" not in found["box"]
        for name in ("switch-state", "switch-action", "switch-scope"):
            assert f'id="{name}"' in found["form"]
        assert re.search(
            r'<span class="switch-track" aria-hidden="true">', found["form"]
        )


def test_the_switch_is_also_there_for_a_product_without_sales_weeks(db):
    """FR-21: the setting is the company's, so a product with no chart still has the switch,
    below the text that replaces the chart."""
    company = Company.objects.create(customer_number="9301", name="Uten salg")
    add_product(company, "30001", [])
    client = logged_in(company)

    response = read(client, "/produkter/30001/")

    assert switch_of(response)["checked"]
    page = response.content.decode()
    assert page.index("Hva skjer med salget?") < page.index("data-unusual-switch")
    # The script needs the box and the button here too, not only the form.
    assert "data-switch-box" in page
    assert "data-switch-save" in page


def test_only_the_product_screen_has_the_switch(company_a):
    """UX-DR25: the overview and Innstillinger have no switch of their own."""
    client = logged_in(company_a)

    assert "data-unusual-switch" not in read(client, "/produkter/").content.decode()
    assert "data-unusual-switch" not in read(client, "/innstillinger/").content.decode()


def test_the_way_back_is_the_page_itself_with_its_query(company_a):
    """AD-10: the hidden field holds the path and the query of the page that shows the switch."""
    found = switch_of(read(logged_in(company_a), f"{DEMO_URL}?x=1"))

    assert found["next"] == f"{DEMO_URL}?x=1"


# --- the change (FR-16, FR-21) ------------------------------------------------------------


def test_switching_off_the_demo_product_confirms_the_old_and_the_new_value(company_a):
    """FR-21, UJ-1 step 4, SM-3 (E8): switched off below the chart, the page reloads with the
    sentence and «Grunnprognose: 41,0 → 21,3», the numbers read from the workbook."""
    client = logged_in(company_a)
    page = read(client, DEMO_URL)

    response = toggle(client, page, EXCLUDED)

    assert response.redirect_chain[-1][0] == DEMO_URL
    sentence, lines = confirmation_of(response)
    assert sentence == "Innstillingen er endret: uvanlige uker holdes nå utenfor."
    assert lines == (
        line(
            change.BASE_FORECAST,
            E8_BEFORE["base_forecast"],
            E8_AFTER["base_forecast"],
        ),
    )
    assert not setting_of(company_a)
    assert not switch_of(response)["checked"]
    assert switch_texts.switch_texts(False).state in switch_of(response)["text"]


def test_switching_back_restores_the_value_and_the_warning_stays(company_a):
    """FR-16, FR-21: switching on again gives the old value back, and the unusual-weeks
    warning neither appears nor disappears in either direction."""
    client = logged_in(company_a)
    before = read(client, DEMO_URL)
    warnings_before = warnings_of(before)
    assert any("uvanlig" in warning for warning in warnings_before)

    off = toggle(client, before, EXCLUDED)
    on = toggle(client, off, INCLUDED)

    assert len(warnings_of(off)) == len(warnings_before)
    unusual_out = next(w for w in warnings_of(off) if "uvanlig" in w)
    unusual_in = next(w for w in warnings_before if "uvanlig" in w)
    assert "holdt utenfor" in unusual_out
    assert "holdt utenfor" not in unusual_in
    assert warnings_of(on) == warnings_before
    sentence, lines = confirmation_of(on)
    assert sentence == "Innstillingen er endret: uvanlige uker tas nå med."
    assert lines == (
        line(
            change.BASE_FORECAST,
            E8_AFTER["base_forecast"],
            E8_BEFORE["base_forecast"],
        ),
    )
    assert setting_of(company_a)


def warnings_of(response):
    """The text of each warning row of the trust panel, in page order."""
    page = response.content.decode()
    return [
        html_module.unescape(re.sub(r"<[^>]+>", "", row)).strip()
        for row in re.findall(r'<li class="warning[^"]*">(.*?)</li>', page, re.DOTALL)
    ]


def test_the_chart_still_marks_the_weeks_and_the_worksheet_lists_them(company_a):
    """FR-16, DR-1: with the weeks left out, the chart still has the marker of each unusual
    week, the calculation lists the excluded weeks and says how many weeks it used; the
    texts are those the worksheet module writes for the same product."""
    client = logged_in(company_a)
    included = read(client, DEMO_URL)
    markers_included = markers_of(included)
    assert markers_included

    excluded = toggle(client, included, EXCLUDED)

    assert len(markers_of(excluded)) == len(markers_included)
    data = company_data.load_company_data(company_a)
    year, week = data.latest_week
    calculation = worksheet_texts.worksheet_texts(
        data.results[DEMO], year, week
    ).calculation
    page = html_module.unescape(excluded.content.decode())
    assert calculation.left_out and calculation.left_out in page
    assert calculation.used_count and calculation.used_count in page


def markers_of(response):
    """The markers of unusual weeks in the chart: solid when taken in, hollow when left out."""
    page = response.content.decode()
    return re.findall(
        r'<path class="m-unusual(?:-out)?"', page.split('<svg class="chart-plot"')[1]
    )


def test_a_product_that_the_setting_does_not_affect_says_unchanged(company_a):
    """FR-21 (UJ-1 step 6): on Strøsand 25 kg week 42 lies outside the 3-week window, so the
    same switch shows «Grunnprognose: 14,3 → 14,3 (uendret)»."""
    client = logged_in(company_a)
    page = read(client, QUIET_URL)
    base = case("E1")["base_forecast"]

    response = toggle(client, page, EXCLUDED)

    assert confirmation_of(response) == (
        "Innstillingen er endret: uvanlige uker holdes nå utenfor.",
        (line(change.BASE_FORECAST, base, base, unchanged=True),),
    )


def test_every_product_of_the_company_follows_the_one_switch(company_a):
    """FR-21: a switch on one product screen changes the setting for the whole company, so
    the switch of another product shows the new state, and so does the settings bar."""
    client = logged_in(company_a)

    toggle(client, read(client, DEMO_URL), EXCLUDED)

    other = read(client, QUIET_URL)
    assert not switch_of(other)["checked"]
    assert "Uvanlige uker: holdes utenfor" in other.content.decode()


def test_the_switch_changes_nothing_but_the_unusual_weeks(company_a):
    """FR-20, FR-21: the method, the window, the factor, the scenario percentage and the
    safety margin keep their saved values."""
    set_settings(
        company_a,
        method="exponential_smoothing",
        window=5,
        smoothing_factor="0.5",
        scenario_percentage=20,
        safety_margin=15,
        unusual_weeks_included=True,
    )
    client = logged_in(company_a)

    toggle(client, read(client, DEMO_URL), EXCLUDED)

    row = CompanySettings.objects.get(company=company_a)
    assert (row.method, row.window, row.scenario_percentage, row.safety_margin) == (
        "exponential_smoothing",
        5,
        20,
        15,
    )
    assert str(row.smoothing_factor) == "0.5"
    assert not row.unusual_weeks_included


def test_a_company_without_a_settings_row_gets_one_with_the_defaults(db):
    """FR-20 (AD-9): the switch makes the row with the FR-20 defaults and the chosen state."""
    company = Company.objects.create(customer_number="9302", name="Uten rad")
    add_product(company, "30001", [10, 12, 11])
    client = logged_in(company)
    assert not CompanySettings.objects.filter(company=company).exists()

    toggle(client, read(client, "/produkter/30001/"), EXCLUDED)

    row = CompanySettings.objects.get(company=company)
    assert row.unusual_weeks_included is False
    assert (row.method, row.window, row.scenario_percentage, row.safety_margin) == (
        defaults.DEFAULT_METHOD,
        defaults.WINDOW.default,
        defaults.SCENARIO_PERCENTAGE.default,
        defaults.SAFETY_MARGIN.default,
    )


# --- repeating, reloading and going back (NFR-10) -----------------------------------------


def test_the_same_state_sent_again_sets_the_same_state_and_says_nothing_changed(
    company_a,
):
    """NFR-10: a second submit of the same form, after the page has been read, does not toggle
    back and says «Ingen innstillinger er endret.»."""
    client = logged_in(company_a)
    first = toggle(client, read(client, DEMO_URL), EXCLUDED)
    assert confirmation_of(first)[1]

    again = client.post(
        URL, {"next": DEMO_URL, "unusual_weeks": [EXCLUDED]}, follow=True
    )

    assert again.status_code == 200
    assert confirmation_of(again) == ("Ingen innstillinger er endret.", ())
    assert not setting_of(company_a)


def test_a_double_submit_before_the_page_is_read_still_confirms_the_whole_change(
    company_a,
):
    """NFR-10 (Story 3.2): two posts in a row keep the settings from before the first, so the
    confirmation still names the change and the value."""
    client = logged_in(company_a)
    data = {"next": DEMO_URL, "unusual_weeks": [EXCLUDED]}

    first = client.post(URL, data)
    second = client.post(URL, data)
    page = client.get(second["Location"])

    assert first.status_code == second.status_code == 302
    sentence, lines = confirmation_of(page)
    assert sentence == "Innstillingen er endret: uvanlige uker holdes nå utenfor."
    assert len(lines) == 1


def test_a_reload_and_a_second_page_show_no_confirmation_again(company_a):
    """NFR-10, UX-DR37: the confirmation is shown once; a reload shows none and no error."""
    client = logged_in(company_a)
    shown = toggle(client, read(client, DEMO_URL), EXCLUDED)
    assert confirmation_of(shown) is not None

    assert confirmation_of(read(client, DEMO_URL)) is None
    assert confirmation_of(read(client, DEMO_URL)) is None


@pytest.mark.parametrize("previous", [True, False])
def test_a_missing_or_unknown_value_saves_nothing_and_says_so(company_a, previous):
    """NFR-10, FR-20: a request without a state, or with one that is not a choice, keeps the
    previous value, whichever it is, and returns to the page with «Ingen innstillinger er
    endret.»."""
    set_settings(company_a, unusual_weeks_included=previous)
    client = logged_in(company_a)

    for data in (
        {"next": DEMO_URL},
        {"next": DEMO_URL, "unusual_weeks": ""},
        {"next": DEMO_URL, "unusual_weeks": "x"},
        {"next": DEMO_URL, "unusual_weeks": ["included", "x"]},
    ):
        response = client.post(URL, data, follow=True)
        assert response.status_code == 200
        assert confirmation_of(response) == ("Ingen innstillinger er endret.", ())
        assert setting_of(company_a) is previous


@pytest.mark.parametrize(
    ("next_page", "goes_to"),
    [
        ("https://evil.example/produkter/", "/produkter/"),
        ("//evil.example/", "/produkter/"),
        ("/innstillinger/", "/produkter/"),
        ("/finnes-ikke/", "/produkter/"),
        ("", "/produkter/"),
        (DEMO_URL, DEMO_URL),
        (f"{DEMO_URL}?x=1", f"{DEMO_URL}?x=1"),
        ("/produkter/?sok=iss", "/produkter/?sok=iss"),
    ],
)
def test_the_way_back_is_a_path_in_the_app_and_anything_else_gives_the_overview(
    company_a, next_page, goes_to
):
    """AD-10: the same return path as Innstillinger: an address outside the app, Innstillinger
    itself and an unknown path give the product overview."""
    response = logged_in(company_a).post(
        URL, {"next": next_page, "unusual_weeks": [EXCLUDED]}
    )

    assert response.status_code == 302
    assert response["Location"] == goes_to


# --- the route's rules (FR-2, AD-7, AD-12) ------------------------------------------------


def test_a_get_gives_the_405_page(company_a):
    """AD-12: the route is reached only by POST, and a GET gets the Norwegian 405 page."""
    response = logged_in(company_a).get(URL)

    assert response.status_code == 405
    assert "Allow" in response and "POST" in response["Allow"]
    assert 'lang="nb"' in response.content.decode()


def test_a_post_without_a_login_goes_to_the_login_page_and_saves_nothing(company_a):
    """FR-1, AD-6: no session, no change."""
    response = Client().post(URL, {"next": DEMO_URL, "unusual_weeks": [EXCLUDED]})

    assert response.status_code == 302
    assert response["Location"] == "/"
    assert setting_of(company_a) is True


def test_a_post_without_the_csrf_token_is_refused_and_saves_nothing(company_a):
    """AD-10, NFR-10: the form is protected, so a request from another site changes nothing."""
    client = Client(enforce_csrf_checks=True)
    client.force_login(company_a)

    response = client.post(URL, {"next": DEMO_URL, "unusual_weeks": [EXCLUDED]})

    assert response.status_code == 403
    assert setting_of(company_a) is True


def test_company_a_switches_only_its_own_setting(two_companies):
    """FR-2, AD-7, SM-4: A uses the switch; B's setting, B's switch and B's pages are
    unchanged and B sees no confirmation of A's change."""
    a, b = two_companies[0].company, two_companies[1].company
    client_a, client_b = logged_in(a), logged_in(b)

    toggle(client_a, read(client_a, "/produkter/10001/"), EXCLUDED)

    assert setting_of(a) is False
    assert not CompanySettings.objects.filter(company=b).exists()
    page_b = read(client_b, "/produkter/10001/")
    assert switch_of(page_b)["checked"]
    assert confirmation_of(page_b) is None
    assert "Testbedrift A" not in page_b.content.decode()


def test_the_post_takes_the_company_from_the_login_and_not_from_the_form(two_companies):
    """AD-7: a company number in the form changes nothing; only the logged-in company's row
    is written."""
    a, b = two_companies[0].company, two_companies[1].company

    logged_in(a).post(
        URL,
        {"next": "/produkter/", "unusual_weeks": [EXCLUDED], "company": b.pk},
    )

    assert not CompanySettings.objects.filter(company=b).exists()
    assert setting_of(a) is False


# --- the look (DESIGN.md «unusual-weeks-switch», NFR-6, NFR-11) ---------------------------


def test_the_track_and_the_knob_have_the_sizes_and_colours_of_the_design():
    """UX-DR25: a 40 × 22 px track and a 16 px white knob; blue with the knob on the right
    when the weeks are included and `field` gray with the knob on the left when they are not;
    the hairline above has 12 px of padding."""
    track, knob = rule(".switch-track"), rule(".switch-knob")

    assert (track["width"], track["height"]) == ("40px", "22px")
    assert track["border-radius"] == "var(--radius-full)"
    assert track["background"] == "var(--color-field)"
    assert (knob["width"], knob["height"]) == ("16px", "16px")
    assert knob["background"] == "var(--color-surface)"
    assert (knob["left"], knob["top"]) == ("3px", "3px")
    assert (
        rule(".switch-input:checked + .switch-track")["background"]
        == "var(--color-blue)"
    )
    assert (
        rule(".switch-input:checked + .switch-track .switch-knob")["transform"]
        == "translateX(18px)"
    )
    row = rule(".unusual-switch")
    assert row["border-top"] == "1px solid var(--color-border)"
    assert row["padding-top"] == "var(--space-3)"


def test_the_box_lies_over_the_track_and_its_focus_ring_is_drawn_on_the_track():
    """NFR-11, UX-DR4: the real checkbox is invisible but stays focusable, and the 3 px blue
    ring shows on the track, 2 px outside, when the box has the keyboard focus."""
    box = rule(".switch-input")
    ring = rule(".switch-input:focus-visible + .switch-track")

    assert box["opacity"] == "0"
    assert (box["width"], box["height"]) == ("40px", "22px")
    assert "display" not in box and "visibility" not in box
    assert ring["outline"] == "3px solid var(--color-blue)"
    assert ring["outline-offset"] == "2px"


def test_the_switch_and_the_button_have_44_pixel_targets_on_a_touch_screen():
    """NFR-6, UX-DR7: the label with its text makes up the target of the 40 × 22 px track,
    and the button «Lagre» is a button, so both are in the rule for touch screens."""
    selector = next(
        selector
        for media, selector, _ in css_rules()
        if media == TOUCH and ".switch" in split_selectors(selector)
    )

    assert {"button", ".switch", ".button-secondary"} <= set(split_selectors(selector))
    assert rule(selector, TOUCH) == {"min-width": "44px", "min-height": "44px"}


def test_forced_colors_keep_the_state_visible():
    """NFR-11: where a browser forces its colours the track gets a border and system colours,
    so that on and off still differ."""
    media = "@media (forced-colors: active)"

    assert rule(".switch-track", media)["border"] == "1px solid ButtonText"
    assert (
        rule(".switch-input:checked + .switch-track", media)["background"]
        == "Highlight"
    )
    assert rule(".switch-knob", media)["background"] == "ButtonText"


def test_the_switch_text_is_body_text_with_only_the_state_in_bold(company_a):
    """UX-DR25: the label rule of the forms (13 px, semibold) does not reach the switch, so only
    the state is bold, and the scope sentence is its own muted line (found in the layout check
    of Story 3.3, when the whole text came out bold and the scope ran into the line before)."""
    found = switch_of(read(logged_in(company_a), DEMO_URL))
    label, scope = rule(".switch"), rule(".switch-scope")

    assert 'class="switch-scope" id="switch-scope"' in found["form"]
    assert label["font-weight"] == "var(--font-body-sm-weight)"
    assert label["font-size"] == "var(--font-body-sm-size)"
    assert label["margin"] == "0"
    assert scope["display"] == "block"
    assert scope["color"] == "var(--color-muted)"
