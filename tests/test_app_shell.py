"""The app shell: the stylesheet and the layout every page shares (Story 1.4;
AD-11, NFR-1, NFR-6, NFR-11).

The tests read the tokens from the DESIGN.md frontmatter, the design's single
source, and use no database.
"""

import json
import os
import re
import shutil
import subprocess
from pathlib import Path

import pytest
from django.contrib.staticfiles import finders
from django.template.loader import render_to_string
from pytest_django.asserts import assertInHTML

REPO_ROOT = Path(__file__).resolve().parents[1]
# docs/DESIGN.md is a symbolic link to this file. A checkout without symbolic
# links turns it into a text file, so the tests read the file itself.
DESIGN = (
    REPO_ROOT
    / "_bmad-output/planning-artifacts/ux-designs/ux-G40-lyamouri-2026-11-15/DESIGN.md"
)
STYLESHEET = REPO_ROOT / "src/web/static/web/app.css"
# Every template that renders a whole page.
PAGES = [
    "web/login.html",
    "400.html",
    "403.html",
    "403_csrf.html",
    "404.html",
    "500.html",
    "503.html",
]
TYPOGRAPHY_PROPERTIES = {
    "fontFamily": "family",
    "fontSize": "size",
    "fontWeight": "weight",
    "lineHeight": "line-height",
}
TOUCH = "@media (pointer: coarse)"
COLOR_VALUE = re.compile(
    r"#[0-9a-f]{3,8}\b|\b(?:rgba?|hsla?|hwb|lab|lch|oklab|oklch)\("
    r"|(?<![\w-])(?:white|black)(?![\w-])",
    re.IGNORECASE,
)
FONT_PROPERTIES = {"font", "font-family", "font-size", "font-weight", "line-height"}
# An outline value that removes the focus ring, such as none, 0 or 0px.
OUTLINE_REMOVED = re.compile(r"(?:^|\s)(?:none|0(?:px)?)(?=\s|$|!)")
# Where the CI runner has no node, the test must fail and not be skipped: the runner image
# of ubuntu-24.04 documents Node.js, so a missing node there is a fault in the run.
NEEDS_NODE = pytest.mark.skipif(
    shutil.which("node") is None and not os.environ.get("CI"),
    reason="node is not installed (a CI run fails instead of skipping)",
)


def design_tokens():
    """Return the colors, typography, rounded and spacing sections of DESIGN.md.

    The frontmatter is YAML with two-space indents and one value per line, so a
    small reader is enough, and the tests need no YAML package. A typography
    role maps to a dict of its four properties.
    """
    frontmatter = DESIGN.read_text(encoding="utf-8").split("---\n")[1]
    sections = {}
    entries = entry = None
    for line in frontmatter.splitlines():
        indent = len(line) - len(line.lstrip())
        key, _, value = line.strip().partition(":")
        key, value = key.strip("'"), value.strip().strip("'")
        if indent == 0:
            entries = sections.setdefault(key, {})
        elif indent == 2:
            entry = entries[key] = value or {}
        elif indent == 4:
            entry[key] = value
    return {
        name: sections[name] for name in ("colors", "typography", "rounded", "spacing")
    }


def token_properties():
    """Return each token's custom property, named as the stylesheet names it, with its value."""
    tokens = design_tokens()
    properties = {f"--color-{name}": value for name, value in tokens["colors"].items()}
    for role, values in tokens["typography"].items():
        assert set(values) == set(TYPOGRAPHY_PROPERTIES), role
        for key, suffix in TYPOGRAPHY_PROPERTIES.items():
            properties[f"--font-{role}-{suffix}"] = values[key]
    properties |= {
        f"--radius-{name}": value for name, value in tokens["rounded"].items()
    }
    properties |= {
        f"--space-{name}": value for name, value in tokens["spacing"].items()
    }
    return properties


def stylesheet():
    """Return the stylesheet without its comments."""
    css = STYLESHEET.read_text(encoding="utf-8")
    return re.sub(r"/\*.*?\*/", "", css, flags=re.DOTALL)


def css_rules():
    """Return (media query, selector, declarations) for every rule in the stylesheet.

    The media query is "" outside @media, and the whitespace in a selector is
    collapsed to single spaces.
    """
    css = stylesheet()
    rules, preludes, start = [], [], 0
    for index, char in enumerate(css):
        if char == "{":
            preludes.append(" ".join(css[start:index].split()))
        elif char == "}":
            prelude = preludes.pop()
            if not prelude.startswith("@"):
                media = preludes[-1] if preludes else ""
                rules.append((media, prelude, declarations(css[start:index])))
        else:
            continue
        start = index + 1
    return rules


def declarations(block):
    """Return the property: value pairs of a declaration block as a dict."""
    pairs = (part.split(":", 1) for part in block.split(";") if part.strip())
    return {name.strip(): value.strip() for name, value in pairs}


def rule(selector, media=""):
    """Return the declarations of the one rule with this selector."""
    (block,) = [b for m, s, b in css_rules() if (m, s) == (media, selector)]
    return block


def test_stylesheet_defines_every_design_token_with_the_same_value():
    """AD-11, NFR-1, UX-DR1: :root holds every token in the DESIGN.md
    frontmatter as a custom property with the same value, and nothing else: 26
    colors, 17 typography roles, 5 radii and 13 spacing values."""
    tokens = design_tokens()

    assert [len(tokens[name]) for name in tokens] == [26, 17, 5, 13]
    assert rule(":root") == token_properties()


def test_rules_take_colors_fonts_and_radii_only_from_the_tokens():
    """AD-11, UX-DR1: outside the top-level :root, no rule defines a custom
    property, so no token is given another value, every var() names a token, no
    color is written as a value, and fonts and radii are var() values. The 16 px
    text in fields on touch screens is the one fixed size."""
    defined = set(token_properties())

    for media, selector, block in css_rules():
        if (media, selector) == ("", ":root"):
            continue
        for name, value in block.items():
            where = (media, selector, name, value)
            assert not name.startswith("--"), where
            assert set(re.findall(r"var\(\s*(--[\w-]+)", value)) <= defined, where
            assert not COLOR_VALUE.search(value), where
            if name in FONT_PROPERTIES or name.endswith("radius"):
                touch_text = (media, name, value) == (TOUCH, "font-size", "16px")
                assert re.fullmatch(r"var\(--[\w-]+\)", value) or touch_text, where


def test_stylesheet_loads_nothing_from_outside_the_app():
    """NFR-1, AD-11, UX-DR2: no import, web font or URL in any letter case, so a
    page needs only the system fonts and this local stylesheet, and runserver
    --insecure finds it in the web app."""
    css = stylesheet().lower()

    for banned in ("@import", "@font-face", "url(", "image-set("):
        assert banned not in css
    assert Path(finders.find("web/app.css")) == STYLESHEET


def test_look_is_flat_without_motion_letter_spacing_or_uppercase():
    """AD-11, UX-DR2, UX-DR4, UX-DR43: no shadows, gradients, transitions or
    animation, no letter-spacing and no uppercase text, in any letter case."""
    css = stylesheet().lower()

    for banned in (
        "shadow",
        "gradient",
        "transition",
        "animation",
        "@keyframes",
        "letter-spacing",
        "uppercase",
    ):
        assert banned not in css


def test_focus_is_a_three_pixel_blue_outline_two_pixels_outside():
    """NFR-11, UX-DR3, UX-DR4: every focusable element shows the blue focus ring,
    and no rule removes an outline, also not with 0px, !important or the
    outline-style and outline-width longhands."""
    assert rule(":focus-visible") == {
        "outline": "3px solid var(--color-blue)",
        "outline-offset": "2px",
    }
    assert not [
        (selector, name, value)
        for _, selector, block in css_rules()
        for name, value in block.items()
        if name in {"outline", "outline-style", "outline-width"}
        and OUTLINE_REMOVED.search(value)
    ]


def test_body_uses_the_system_font_with_tabular_numerals():
    """NFR-1, UX-DR2: the text uses the system UI stack, not a web font, and
    every number has tabular numerals."""
    body = rule("body")

    assert body["font-family"] == "var(--font-body-family)"
    assert body["font-variant-numeric"] == "tabular-nums"
    assert token_properties()["--font-body-family"].startswith("system-ui,")


def test_header_is_navy_and_wraps_instead_of_being_cut_off():
    """NFR-6, UX-DR7, UX-DR14: the app header has the header colors and 10 × 20
    px padding, and wraps its items onto more lines on a narrow screen."""
    header = rule(".app-header")

    assert header["background"] == "var(--color-header)"
    assert header["color"] == "var(--color-on-header)"
    assert header["padding"] == "10px var(--space-5)"
    assert header["flex-wrap"] == "wrap"


def test_touch_screens_get_44_pixel_targets_and_16_pixel_fields():
    """NFR-6, UX-DR7, UX-DR14: on a touch screen, buttons, fields, selects, text
    areas, the unusual-weeks switch (Story 3.3), stand-alone links, the links of the product
    list, the links of the app header and the summary of the table below the chart (Story
    4.2, measured at 37 px) are at least 44 × 44 px, and fields use 16 px text."""
    targets = (
        'button, input:not([type="radio"], [type="checkbox"]), select, textarea, '
        ".standalone-link, .button-secondary, .choice, .switch, .pcard, .prow, "
        ".header-nav a, summary"
    )

    assert rule(targets, TOUCH) == {"min-width": "44px", "min-height": "44px"}
    assert rule(FIELDS_TOUCH, TOUCH) == {"font-size": "16px"}


def split_selectors(text):
    """The selectors of a list, split at the commas that are not inside parentheses."""
    return [part.strip() for part in re.split(r",\s*(?![^()]*\))", text)]


def specificity(selector):
    """The specificity (ids, classes, attributes and pseudo-classes, elements and
    pseudo-elements) of a selector as this stylesheet writes them: elements, `#id`,
    `.class`, `[attribute]`, `:pseudo-class`, `::pseudo-element` and `:not(…)`, which
    counts as its most specific argument."""
    inner = max(
        (
            specificity(argument)
            for part in re.findall(r":not\(([^)]*)\)", selector)
            for argument in split_selectors(part)
        ),
        default=(0, 0, 0),
    )
    selector = re.sub(r":not\([^)]*\)", "", selector)
    pseudo_elements = len(re.findall(r"::[a-z-]+", selector))
    selector = re.sub(r"::[a-z-]+", "", selector)
    pseudo_classes = len(re.findall(r":[a-z-]+(?:\([^)]*\))?", selector))
    selector = re.sub(r":[a-z-]+(?:\([^)]*\))?", "", selector)
    own = (
        selector.count("#"),
        selector.count("[") + len(re.findall(r"\.[a-z-]+", selector)) + pseudo_classes,
        len(re.findall(r"(?:^|[\s>+~])[a-z]+", selector)) + pseudo_elements,
    )
    return tuple(a + b for a, b in zip(own, inner, strict=True))


FIELDS_TOUCH = 'input:not([type="radio"], [type="checkbox"]), select, textarea'
FIELD_ELEMENT = re.compile(r"(?<![\w.#-])(input|select|textarea)\b")


def test_the_touch_rule_for_the_size_of_a_field_is_as_specific_as_every_base_rule():
    """NFR-6, UX-DR7, DESIGN.md (the cleanup of Story 2.11): a phone zooms in on a field
    with text under 16 px, so the touch rule must win. It once did not: `input, select,
    textarea` (0, 0, 1) lost to `input[type="search"]` (0, 1, 1) and the fields kept 15 px.
    Every rule outside the touch block that sets the font size of a field, whatever its
    shape (`.search input`, `input:focus`, a rule inside another media query), has a
    selector that the touch rule equals or beats and comes before it in the stylesheet;
    none uses `!important` or the `font` shorthand, which the touch rule would not beat.
    The test models the cascade, and the real proof is the computed size in a browser
    (the cleanup spec)."""
    rules = css_rules()
    touch_index = next(
        i
        for i, (media, selector, _) in enumerate(rules)
        if (media, selector) == (TOUCH, FIELDS_TOUCH)
    )
    touch = {
        re.match(r"[a-z]+", part)[0]: specificity(part)
        for part in split_selectors(FIELDS_TOUCH)
    }
    assert set(touch) == {"input", "select", "textarea"}
    checked = []
    for index, (media, selectors, declared) in enumerate(rules):
        if media == TOUCH or not ({"font-size", "font"} & set(declared)):
            continue
        for selector in split_selectors(selectors):
            found = FIELD_ELEMENT.search(selector)
            if found is None:
                continue
            checked.append(selector)
            assert "font" not in declared, selector
            assert all("!important" not in value for value in declared.values()), (
                selector
            )
            assert index < touch_index, selector
            assert touch[found[1]] >= specificity(selector), (selector, touch[found[1]])

    assert 'input[type="search"]' in checked, (
        "the base rules must exist for the test to mean anything"
    )


def test_the_specificity_helper_counts_what_the_stylesheet_uses():
    """NFR-6, UX-DR7: the helper of the test above: elements, ids, classes, attributes,
    pseudo-classes, pseudo-elements, descendants and `:not(…)` with a list inside."""
    assert specificity("input") == (0, 0, 1)
    assert specificity('input[type="search"]') == (0, 1, 1)
    assert specificity('input:not([type="radio"], [type="checkbox"])') == (0, 1, 1)
    assert specificity("input:not(.a, #b)") == (1, 0, 1)
    assert specificity(".pcard") == (0, 1, 0)
    assert specificity("#a .b") == (1, 1, 0)
    assert specificity(".search input") == (0, 1, 1)
    assert specificity("input:focus") == (0, 1, 1)
    assert specificity("input::placeholder") == (0, 0, 2)
    assert specificity('form input[type="search"]') == (0, 1, 2)
    assert split_selectors("a:not(.b, .c), d") == ["a:not(.b, .c)", "d"]


def test_the_group_headings_are_flush_below_the_search_and_set_apart_only_between_visible_groups():
    """UX-DR16, NFR-11 (code review): the first visible group heading sits right below the
    search field and the message, and a visible group that follows another visible group
    is set apart, also when a search hides the first group (the old `:first-child` and
    `:first-of-type` rules counted hidden groups). The status region has no rule of its
    own, so it takes no space while it is empty."""
    assert rule(".grp")["margin"] == "0 var(--space-1) var(--space-2)"
    assert rule(".group:not([hidden]) ~ .group:not([hidden]) .grp") == {
        "margin-top": "var(--space-6)"
    }
    selectors = [selector for _, selector, _ in css_rules()]
    assert all(selector != ".search-status" for selector in selectors)
    assert all(
        "first-child" not in s and "first-of-type" not in s
        for s in selectors
        if ".group" in s
    )


def test_touch_screens_hide_the_keyboard_hint_and_give_the_new_links_44_pixel_targets():
    """NFR-6, UX-DR7, UX-DR36 (Story 2.11): a touch screen has no keyboard to use the hint
    with, so it is hidden; the previous and next links, the link of no match, the link of
    step 2, the button of the review and the skip link (Story 4.2, measured at 38,5 px) are
    at least 44 × 44 px."""
    targets = ".neighbours a, .no-match a, .path a, .start-link, .skip-link"

    assert rule(".keys", TOUCH) == {"display": "none"}
    assert rule(targets, TOUCH) == {
        "display": "inline-flex",
        "align-items": "center",
        "min-width": "44px",
        "min-height": "44px",
    }
    assert "display" not in rule(".keys")


def test_the_week_path_and_the_figures_stack_on_narrow_screens():
    """NFR-6, UX-DR7: the four figures are two and two up to 900 px, and the two steps of
    the path stand one above the other up to 600 px, so nothing is cut off at 320 px."""
    assert rule(".stats", "@media (max-width: 900px)") == {
        "grid-template-columns": "repeat(2, minmax(0, 1fr))"
    }
    assert rule(".path", "@media (max-width: 600px)") == {
        "grid-template-columns": "minmax(0, 1fr)"
    }


def test_a_hidden_element_stays_hidden_whatever_its_display_rule_says():
    """AD-11, UX-DR19: the script hides a card, a group or the message with the `hidden`
    attribute, and a card is a grid, so the attribute must win over `display`."""
    assert rule("[hidden]") == {"display": "none !important"}


@pytest.mark.parametrize("template", PAGES)
def test_every_page_has_the_shell(template):
    """NFR-11, NFR-6, NFR-1, AD-11, UX-DR7, UX-DR14, UX-DR44: Norwegian as the language,
    the responsive viewport tag, the empty icon, the local stylesheet, the
    logged-out header with only the wordmark, one h1, and no script or URL with
    a host."""
    html = render_to_string(template)

    assert html.startswith("<!doctype html>\n")
    assert '<html lang="nb">' in html
    assertInHTML(
        '<meta name="viewport" content="width=device-width, initial-scale=1">', html
    )
    assertInHTML('<link rel="icon" href="data:,">', html)
    assert re.search(
        r'<link rel="stylesheet" href="/static/web/app\.css\?v=\d+">', html
    )
    assertInHTML(
        '<header class="app-header"><span class="wordmark">Prognose</span></header>',
        html,
    )
    assert html.count("<h1") == 1
    assert "<script" not in html
    assert not re.search(r'(?:src|href)="(?:[a-z]+:)?//', html)


def test_focus_ring_in_the_app_header_is_white():
    """NFR-11, UX-DR4, UX-DR14: a focused control in the app header gets a white
    outline instead of the blue one, which gives only about 2.4:1 on navy, under
    the 3:1 of WCAG 1.4.11. It is no thinner and no nearer than the blue ring."""
    blue = rule(":focus-visible")
    header = rule(".app-header :focus-visible")

    assert blue["outline"] == "3px solid var(--color-blue)"
    assert blue["outline-offset"] == "2px"
    assert header == {"outline-color": "var(--color-on-header)"}
    tokens = token_properties()
    assert tokens["--color-on-header"] == "#FFFFFF"
    assert tokens["--color-header"] == "#0E2236"


def test_script_reloads_a_page_that_the_browser_restores_from_its_cache():
    """NFR-10, AD-6, AD-10, AD-11: app.js reloads a page that Safari restores
    from its back/forward cache (`pageshow` with `persisted`), so Back after
    «Logg ut» asks the server. It makes no request of its own and names no address
    with a host (NFR-1). The one value it keeps, the scroll position of the product list,
    is checked in `test_the_script_keeps_only_the_scroll_position_of_the_list`."""
    script = finders.find("web/app.js")
    source = Path(script).read_text(encoding="utf-8")
    code = "\n".join(
        line for line in source.splitlines() if not line.lstrip().startswith("//")
    )

    assert 'addEventListener("pageshow"' in code
    assert "event.persisted" in code
    assert "window.location.reload()" in code
    for forbidden in (
        "fetch(",
        "XMLHttpRequest",
        "localStorage",
        "cookie",
    ):
        assert forbidden not in code
    assert not re.search(r"https?://|//[a-z]", code)


def test_the_script_keeps_only_the_scroll_position_of_the_list():
    """AD-11, UX-DR36, NFR-1: app.js keeps one value, the scroll position of the product
    list, in `sessionStorage` under one key, so it goes with the tab and is gone when the
    tab closes. Every access to storage is in a `try`, so a browser without storage or
    with a refusal leaves the list at the top. It sets no cookie, uses no `localStorage`
    and makes no request."""
    source = Path(finders.find("web/app.js")).read_text(encoding="utf-8")
    code = "\n".join(
        line for line in source.splitlines() if not line.lstrip().startswith("//")
    )

    assert code.count("sessionStorage.") == 2
    assert 'SCROLL_KEY = "prognose.list-scroll"' in code
    assert code.count("sessionStorage.setItem(SCROLL_KEY") == 1
    assert code.count("sessionStorage.getItem(SCROLL_KEY") == 1
    assert code.count("try {") == code.count("} catch {") == 2
    for forbidden in ("localStorage", "document.cookie", "fetch(", "XMLHttpRequest"):
        assert forbidden not in code


def test_pages_without_a_login_have_no_script(client):
    """NFR-1, AD-11: the login page and the error pages load no script, so the
    logged-out pages work as plain HTML."""
    assert "<script" not in client.get("/").content.decode()
    assert "<script" not in client.get("/finnes-ikke/").content.decode()


def test_the_product_screen_has_two_columns_that_become_one_up_to_900_px():
    """NFR-6, UX-DR6, UX-DR7: from 901 px the list (392 px, 340 px up to 1180 px) and the
    product scroll on their own; up to 900 px one column with the product first on
    screen and no scroll frame; below 1181 px the panels stack."""
    narrow, one_column = "@media (max-width: 1180px)", "@media (max-width: 900px)"

    assert rule(".shell")["grid-template-columns"] == (
        "var(--space-list-width) minmax(0, 1fr)"
    )
    assert rule(".list")["overflow-y"] == rule(".detail")["overflow-y"] == "auto"
    assert rule(".decide")["grid-template-columns"] == "repeat(2, minmax(0, 1fr))"
    assert rule(".shell", narrow)["grid-template-columns"] == (
        "var(--space-list-width-narrow) minmax(0, 1fr)"
    )
    assert rule(".decide", narrow)["grid-template-columns"] == "minmax(0, 1fr)"
    assert rule(".shell", one_column) == {
        "display": "flex",
        "flex-direction": "column",
    }
    assert rule(".detail", one_column)["order"] == "-1"
    assert rule(".detail", one_column)["overflow"] == "visible"
    assert rule(".list", one_column)["overflow"] == "visible"
    assert rule(".has-shell", one_column)["height"] == "auto"
    tokens = design_tokens()["spacing"]
    assert (tokens["list-width"], tokens["list-width-narrow"]) == ("392px", "340px")


def test_the_skip_link_is_out_of_sight_until_it_has_focus():
    """UX-DR44: the skip link «Gå til produktet» moves off screen without display:none, so
    it stays the first focusable element, and shows when it has focus."""
    hidden, shown = rule(".skip-link"), rule(".skip-link:focus")

    assert hidden["transform"] == "translateY(-100%)"
    assert "display" not in hidden
    assert shown["transform"] == "none"


def test_the_decision_and_the_trust_panel_use_the_colors_of_the_design():
    """UX-DR20, UX-DR22, UX-DR24: the quantity is blue and 0 or «–» ink, the trust labels
    are green, amber and red on their tints, and data problems are red-tint and demand
    patterns amber-tint."""
    assert rule(".big .quantity")["color"] == "var(--color-blue)"
    assert rule(".big .quantity-ink")["color"] == "var(--color-ink)"
    assert rule(".big .quantity")["font-size"] == "var(--font-order-number-size)"
    for kind, color in (("hoy", "green"), ("middels", "amber"), ("lav", "red")):
        assert rule(f".pill-{kind}") == {
            "background": f"var(--color-{color}-tint)",
            "color": f"var(--color-{color})",
        }
    assert rule(".warning-data")["background"] == "var(--color-red-tint)"
    assert rule(".warning-pattern")["background"] == "var(--color-amber-tint)"
    assert rule(".icon-square-outline")["stroke"] == "var(--color-red)"
    assert rule(".icon-triangle")["fill"] == "var(--color-amber)"
    assert rule(".icon-ring")["stroke"] == "var(--color-red)"


def test_the_product_list_and_the_settings_bar_have_the_styles_of_the_design():
    """UX-DR7, UX-DR15 to UX-DR18, UX-DR44: a card without a forecast has the dashed red
    border and the red reason, the selected one the blue-tint fill and the solid blue border,
    which win over the dashed one, a quantity is blue and «–» or 0 is ink in a card, and the
    settings bar wraps with the note pushed to the right. The old table has no rules."""
    assert rule(".pcard.nofc")["border"] == "2px dashed var(--color-red)"
    assert rule('.pcard.nofc[aria-current="page"]')["border"] == (
        "2px solid var(--color-blue)"
    )
    selected = rule('.pcard[aria-current="page"]')
    assert selected["background"] == "var(--color-blue-tint)"
    assert selected["border"] == "2px solid var(--color-blue)"
    assert rule(".pcard .reason")["color"] == "var(--color-red)"
    assert rule(".pcard .qty b")["color"] == "var(--color-blue)"
    assert rule(".pcard .qty .qty-ink")["color"] == "var(--color-ink)"
    assert rule('.prow[aria-current="page"]')["background"] == "var(--color-blue-tint)"
    assert rule(".settings-bar")["flex-wrap"] == "wrap"
    assert rule(".settings-bar")["background"] == "var(--color-surface)"
    assert rule(".settings-note")["margin-left"] == "auto"
    assert ".product-table" not in STYLESHEET.read_text(encoding="utf-8")
    assert "overflow" not in rule(".list-column")


def test_a_static_file_has_its_modification_time_in_its_url(monkeypatch, tmp_path):
    """AD-11, NFR-1 (the Safari test of Story 2.10): the `asset` tag gives the file's
    modification time as its version, so a changed file has a new address and a browser
    that cached the old one asks again."""
    from web.templatetags import prognose

    file = tmp_path / "app.js"
    file.write_text("// one\n", encoding="utf-8")
    monkeypatch.setattr(finders, "find", lambda path: str(file))

    os.utime(file, (1_000_000_000, 1_000_000_000))
    first = prognose.asset("web/app.js")
    os.utime(file, (1_000_000_500, 1_000_000_500))
    second = prognose.asset("web/app.js")

    assert first == "/static/web/app.js?v=1000000000"
    assert second == "/static/web/app.js?v=1000000500"
    monkeypatch.undo()
    real = prognose.asset("web/app.js")
    assert (
        real
        == f"/static/web/app.js?v={int(os.stat(STYLESHEET.with_name('app.js')).st_mtime)}"
    )


def test_a_static_file_that_is_not_found_has_its_plain_url_without_a_version():
    """AD-11, NFR-1 (Story 2.10, BH2-6): when `finders.find` finds nothing, the `asset` tag
    gives the unversioned static URL and does not fail, so a page still renders; the
    file is then fetched by its plain address, as before the version was added."""
    from web.templatetags import prognose

    assert finders.find("web/missing.css") is None
    assert prognose.asset("web/missing.css") == "/static/web/missing.css"


def test_the_pages_ask_for_the_current_script_and_stylesheet_of_the_files(client):
    """AD-11 (the Safari test of Story 2.10): the login page links the stylesheet with the
    version of the file on disk."""
    html = client.get("/").content.decode()

    version = int(os.stat(STYLESHEET).st_mtime)
    assert f'href="/static/web/app.css?v={version}"' in html


# Runs the real app.js against a minimal document: one chart frame whose width grows between
# the run of the script and the load of the page, and a reader who touches the chart or only
# scrolls the page.
DRIVER = """
const vm = require("vm");
const fs = require("fs");
const source = fs.readFileSync(process.argv[1], "utf8");
function run(steps) {
  const windowListeners = {};
  const frameListeners = {};
  const frame = {
    scrollLeft: 0,
    scrollWidth: 1000,
    addEventListener: (name, fn) => { frameListeners[name] = fn; },
  };
  // The script now has two listeners for «load» (the scroll and the hint), so the fake keeps
  // them all and calls them in the order they were added, as a browser does.
  const window = {
    addEventListener: (name, fn) => { (windowListeners[name] = windowListeners[name] || []).push(fn); },
    location: { reload() {} },
  };
  const document = {
    querySelectorAll: (selector) => (selector === "[data-chart-frame]" ? [frame] : []),
    querySelector: () => null,
  };
  vm.runInNewContext(source, { window, document });
  const seen = [frame.scrollLeft];
  for (const step of steps) {
    if (step === "grow") frame.scrollWidth = 1500;
    else if (step.startsWith("frame:")) frameListeners[step.slice(6)] && frameListeners[step.slice(6)]();
    else (windowListeners[step] || []).forEach((fn) => fn());
    seen.push(frame.scrollLeft);
  }
  return seen;
}
console.log(JSON.stringify({
  plain: run(["load"]),
  grown: run(["grow", "load"]),
  chartTouched: run(["frame:pointerdown", "grow", "load"]),
  pageScrolled: run(["wheel", "grow", "load"]),
}));
"""


# Where the CI runner has no node, the test must fail and not be skipped: the runner image
# of ubuntu-24.04 documents Node.js, so a missing node there is a fault in the run.
@NEEDS_NODE
def test_the_script_scrolls_a_chart_frame_to_its_right_edge_unless_the_reader_has_touched_it():
    """AD-11, NFR-6 (the Safari test of Story 2.10): the frame is scrolled to its right edge
    when the script runs and again when the page has loaded, so a frame laid out later is
    still opened at the newest weeks; a reader who touched the chart before the load is left
    where they are, and a reader who only scrolled the page is not."""
    result = subprocess.run(
        ["node", "-e", DRIVER, finders.find("web/app.js")],
        capture_output=True,
        text=True,
        check=True,
    )
    seen = json.loads(result.stdout)

    assert seen["plain"] == [1000, 1000]
    assert seen["grown"] == [1000, 1000, 1500]
    # The scroll at the start is made before the reader can touch the chart; after the
    # touch and the growth, the load leaves the frame where it was.
    assert seen["chartTouched"] == [1000, 1000, 1000, 1000]
    # A scroll of the page is not a touch of the chart, so the late scroll still happens.
    assert seen["pageScrolled"] == [1000, 1000, 1000, 1500]


# Runs the real app.js against a minimal document with one chart frame and the hint under it.
HINT_DRIVER = """
const vm = require("vm");
const fs = require("fs");
const source = fs.readFileSync(process.argv[1], "utf8");
// widths are [scrollWidth, clientWidth] of the frame at the start, after the page has loaded
// and after the window has changed size.
function run(options) {
  const windowListeners = {};
  const attributes = {};
  const frame = {
    scrollLeft: 0,
    scrollWidth: options.start[0],
    clientWidth: options.start[1],
    addEventListener() {},
    setAttribute: (name, value) => { attributes[name] = value; },
    removeAttribute: (name) => { delete attributes[name]; },
  };
  const hint = { id: "chart-scroll-hint", hidden: true };
  const document = {
    querySelectorAll: (selector) => (selector === "[data-chart-frame]" && !options.noFrame ? [frame] : []),
    querySelector: (selector) => (selector === "[data-chart-hint]" && !options.noHint ? hint : null),
  };
  // The script has several listeners for «load», so the fake keeps them all, in order.
  const window = {
    addEventListener: (name, fn) => { (windowListeners[name] = windowListeners[name] || []).push(fn); },
    location: { reload() {} },
  };
  vm.runInNewContext(source, { window, document });
  const state = () => ({ hidden: hint.hidden, describedby: attributes["aria-describedby"] || null });
  const fire = (name, widths) => {
    [frame.scrollWidth, frame.clientWidth] = widths;
    (windowListeners[name] || []).forEach((fn) => fn());
    return state();
  };
  const atStart = state();
  // A browser may lay the frame out later: the page has loaded and the widths are not the first ones.
  const afterLoad = fire("load", options.load);
  // The window changes size: the frame now fits (or no longer fits) its content.
  const afterResize = fire("resize", options.resize);
  return { atStart, afterLoad, afterResize };
}
console.log(JSON.stringify({
  overflows: run({ start: [1500, 600], load: [600, 600], resize: [1500, 600] }),
  fits: run({ start: [600, 600], load: [1500, 600], resize: [600, 900] }),
  noFrame: run({ start: [1500, 600], load: [1500, 600], resize: [1500, 600], noFrame: true }),
  noHint: run({ start: [1500, 600], load: [1500, 600], resize: [1500, 600], noHint: true }),
}));
"""


@NEEDS_NODE
def test_the_script_shows_the_scroll_hint_only_while_the_chart_frame_overflows():
    """NFR-6, AD-11 (Improvement 2, decision 3): the hint is shown and tied to the frame with
    aria-describedby only while the frame's content is wider than the frame; it goes away
    again (and back) when the page has loaded or the window changes so that the chart fits or
    no longer fits, and a page without a chart frame
    or without the hint is left alone."""
    result = subprocess.run(
        ["node", "-e", HINT_DRIVER, finders.find("web/app.js")],
        capture_output=True,
        text=True,
        check=True,
    )
    seen = json.loads(result.stdout)

    shown = {"hidden": False, "describedby": "chart-scroll-hint"}
    gone = {"hidden": True, "describedby": None}
    # Each case passes through three moments: the start of the script, the load of the page and
    # a change of the window, and the hint and aria-describedby follow the widths at each.
    assert seen["overflows"] == {
        "atStart": shown,
        "afterLoad": gone,
        "afterResize": shown,
    }
    assert seen["fits"] == {"atStart": gone, "afterLoad": shown, "afterResize": gone}
    assert seen["noFrame"] == {"atStart": gone, "afterLoad": gone, "afterResize": gone}
    assert seen["noHint"] == {"atStart": gone, "afterLoad": gone, "afterResize": gone}


def test_the_scroll_hint_is_hidden_in_the_markup_and_the_frame_does_not_point_to_it():
    """NFR-6, AD-11 (Improvement 2, decision 3): without the script no sentence shows. The
    hint is in the page with the `hidden` attribute and the exact sentence of the Message
    Catalogue, and the frame has no aria-describedby of its own: the script adds it only
    while the hint is shown, so a hidden sentence is never read out for a chart that fits."""
    template = (REPO_ROOT / "src/web/templates/web/_chart.html").read_text(
        encoding="utf-8"
    )

    hint = re.search(r"<p [^>]*data-chart-hint[^>]*>([^<]*)</p>", template)
    assert hint, "the scroll hint of _chart.html was not found"
    assert " hidden" in hint[0]
    assert 'id="chart-scroll-hint"' in hint[0]
    assert hint[1] == "Rull sidelengs for å se eldre uker."
    frame = re.search(r"<div [^>]*data-chart-frame[^>]*>", template)[0]
    assert "aria-describedby" not in frame
    assert template.count("data-chart-hint") == 1


# Runs the real app.js against a small fake list: three products in two groups, a search
# field, the message for no match and a storage that can refuse. Shared by every test below:
# the sequence-specific part (what `build()` is called with, and what is asserted) is each
# test's own suffix, appended to this common `build()`/`state()` setup.
LIST_DRIVER_SETUP = """
const vm = require("vm");
const fs = require("fs");
const source = fs.readFileSync(process.argv[1], "utf8");

function build(options) {
  const document = { activeElement: null };
  // `options.store` is a pre-existing shared stored-object reference (so two `build()` calls
  // can simulate two successive page loads sharing one `sessionStorage`, as Back does);
  // `options.stored` keeps its old meaning, a single starting value for a fresh store.
  const stored =
    options.store !== undefined
      ? options.store
      : options.stored === undefined
        ? {}
        : { "prognose.list-scroll": options.stored };
  const link = (href, name) => {
    const element = {
      hidden: false,
      getAttribute: (attribute) => (attribute === "href" ? href : null),
      querySelector: (selector) => (selector === ".nm" ? { textContent: name } : null),
      focus() { document.activeElement = element; },
    };
    return element;
  };
  const links = [
    link("/produkter/10007/", "Isskrape"),
    link("/produkter/10012/", "Strøsand 25 kg"),
    link("/produkter/H10001/", "Hammer"),
  ];
  (options.hiddenLinks || []).forEach((hidden, index) => { links[index].hidden = hidden; });
  const group = (members) => ({
    hidden: false,
    querySelectorAll: (selector) =>
      members.filter((member) => !(selector.includes(":not([hidden])") && member.hidden)),
  });
  const groups = [group(links.slice(0, 2)), group(links.slice(2))];
  // The region holds what the server put in it: nothing, the message for no match, or the
  // count of matches (statusPrefilled "none" or "count:3"). A written fragment is what a
  // template's clone is: the match count's is a fragment whose first element is the sentence.
  const element = (attributes, text) => ({
    sentence: text,
    textContent: text,
    getAttribute: (name) => (name in attributes ? attributes[name] : null),
    setAttribute(name, value) { attributes[name] = value; },
  });
  const prefilled = options.statusPrefilled;
  const status = {
    firstElementChild:
      prefilled === "none" || prefilled === true
        ? element({}, "Ingen produkter passer søket.")
        : prefilled
          ? element({ "data-count": prefilled.split(":")[1] }, "tre")
          : null,
    writes: 0,
    replaceChildren(node) {
      this.firstElementChild = node ? node.firstElementChild || node : null;
      this.writes += 1;
    },
  };
  const template = { content: { cloneNode: () => element({}, "Ingen produkter passer søket.") } };
  const matchTemplate = {
    dataset: { singular: "1 produkt passer søket.", plural: "{count} produkter passer søket." },
    content: { cloneNode: () => ({ firstElementChild: element({}, "") }) },
  };
  const listeners = {};
  const windowListeners = {};
  const field = {
    value: options.field || "",
    addEventListener: (name, fn) => { listeners["field:" + name] = fn; },
    focus() { document.activeElement = field; },
  };
  const list = {
    scrollTop: 0,
    querySelectorAll: (selector) => (selector === ".group" ? groups : links),
    querySelector: (selector) =>
      ({
        "[data-search-status]": status,
        "template[data-no-match]": template,
        "template[data-match-count]": matchTemplate,
      })[selector] || null,
    addEventListener: (name, fn) => { listeners["list:" + name] = fn; },
  };
  // `options.onProductScreen` stands for the product screen's own `#valgt-produkt` `<main>`
  // (product.html:13, rendered unconditionally, regardless of sales history) -- independent
  // of `[data-chart-frame]`/`chartFrames`, which stays empty here exactly as it always has.
  const valgtProdukt = options.onProductScreen ? { id: "valgt-produkt" } : null;
  document.querySelector = (selector) =>
    ({
      "[data-product-list]": list,
      "[data-product-search]": field,
      "#valgt-produkt": valgtProdukt,
    })[selector] || null;
  document.querySelectorAll = () => [];
  const storage = {
    getItem: (key) => { if (options.refuse) throw new Error("no"); return key in stored ? stored[key] : null; },
    setItem: (key, value) => { if (options.refuse) throw new Error("no"); stored[key] = value; },
  };
  vm.runInNewContext(source, {
    window: {
      addEventListener: (name, fn) => { windowListeners[name] = fn; },
      location: { reload() {} },
    },
    document,
    sessionStorage: storage,
  });
  const type = (text) => { field.value = text; listeners["field:input"](); };
  const press = (key, extra) => {
    let prevented = false;
    listeners["list:keydown"](Object.assign({ key, preventDefault() { prevented = true; } }, extra));
    return prevented;
  };
  const focused = () =>
    document.activeElement === field ? "field" : document.activeElement ? document.activeElement.getAttribute("href") : null;
  const click = () =>
    listeners["list:click"]({ target: { closest: () => links[0] } });
  // The product screen never registers a `pagehide` listener (that is the fix): calling it
  // unconditionally would throw there, so `leave()` is a no-op when there is none to call --
  // itself part of what the new tests below prove.
  const leave = () => {
    if (windowListeners.pagehide) {
      windowListeners.pagehide();
    }
  };
  // Dispatches the real `pageshow` listener (app.js:10-15) with `persisted: true`, the same
  // event Safari fires when it restores a page from its back/forward cache (AD-6, NFR-10) --
  // standing in for that restore, including the `suppressScrollSaveForReload` flag it now sets
  // and the `window.location.reload()` call it makes (a no-op in this fake window).
  const restoreFromCache = () => {
    windowListeners.pageshow({ persisted: true });
  };
  return {
    links,
    groups,
    status,
    field,
    list,
    stored,
    type,
    press,
    focused,
    click,
    leave,
    restoreFromCache,
    document,
  };
}

const state = (page) => ({
  links: page.links.map((l) => l.hidden),
  groups: page.groups.map((g) => g.hidden),
  noMatch: page.status.firstElementChild !== null && page.status.firstElementChild.getAttribute("data-count") === null,
  said: page.status.firstElementChild === null ? "" : page.status.firstElementChild.textContent,
  statusNeverHidden: page.status.hidden === undefined,
});
"""

LIST_DRIVER = (
    LIST_DRIVER_SETUP
    + """
const out = {};
let page = build({});
out.start = state(page);
page.type("isskr"); out.name = state(page);
page.type("STRØSAND"); out.upperCase = state(page);
page.type("10012"); out.number = state(page);
page.type("  hammer "); out.trimmed = state(page);
page.type("h100"); out.numberCase = state(page);
page.type("zzz"); out.none = state(page);
page.type(""); out.cleared = state(page);
page.type("100"); out.several = state(page);
page.type("s"); out.two = state(page);
page.type("   "); out.blanks = state(page);

// A page that the server filtered (the other products are in the page, hidden): the text can
// be changed to bring back products the search had hidden.
page = build({ field: "isskr", hiddenLinks: [false, true, true] });
out.onLoad = state(page);
page.type("str"); out.broadened = state(page);
page.type(""); out.broadenedAll = state(page);
page = build({ field: "zzz", hiddenLinks: [true, true, true], statusPrefilled: true });
out.serverNoMatch = state(page);
out.writesAtLoad = page.status.writes;
page.type("isskr"); out.serverNoMatchThenMatch = state(page);
page.type("zzzz"); page.type("zzzzz"); out.writes = page.status.writes;

// A page that the server filtered with three matches has already said so, so the script
// writes nothing at load, nothing for the same count again, and the new count when it changes.
page = build({ field: "100", statusPrefilled: "count:3" });
out.serverCount = state(page);
out.serverCountWritesAtLoad = page.status.writes;
page.type("100"); page.type("100 "); out.serverCountSame = page.status.writes;
page.type("s"); out.serverCountChanged = [page.status.writes, page.status.firstElementChild.textContent];

page = build({});
page.document.activeElement = page.field;
const steps = [];
steps.push(page.press("ArrowUp") + ":" + page.focused());
steps.push(page.press("ArrowDown") + ":" + page.focused());
steps.push(page.press("ArrowDown") + ":" + page.focused());
steps.push(page.press("ArrowUp") + ":" + page.focused());
steps.push(page.press("ArrowUp") + ":" + page.focused());
steps.push(page.press("ArrowDown", { shiftKey: true }) + ":" + page.focused());
steps.push(page.press("Enter") + ":" + page.focused());
out.keys = steps;

page = build({});
page.type("strø");
page.document.activeElement = page.field;
out.skipsHidden = [page.press("ArrowDown"), page.focused()];

page = build({});
page.list.scrollTop = 120;
page.click();
out.saved = page.stored["prognose.list-scroll"];
out.restored = build({ stored: "120" }).list.scrollTop;
out.refused = build({ refuse: true }).list.scrollTop;
page = build({ refuse: true });
page.list.scrollTop = 5;
page.click();
out.refusedClick = page.list.scrollTop;
page = build({});
page.list.scrollTop = 33;
page.leave();
out.leftBy = page.stored["prognose.list-scroll"];
page = build({ refuse: true });
try { page.leave(); out.leftRefused = true; } catch { out.leftRefused = false; }
console.log(JSON.stringify(out));
"""
)


@NEEDS_NODE
def test_the_script_filters_the_list_moves_between_products_and_keeps_the_scroll_position():
    """AD-11, UX-DR19, UX-DR36: while typing, the list keeps the products whose number or
    name contains the text without regard to case (as the server does), hides a group with
    no product left and shows the message for no match; ↑ and ↓ move between the visible
    products and from the search field; a key with a modifier and Enter are left to the
    browser; the scroll position is saved when a product is selected and restored on the
    next page, and a storage that refuses breaks nothing."""
    result = subprocess.run(
        ["node", "-e", LIST_DRIVER, finders.find("web/app.js")],
        capture_output=True,
        text=True,
        check=True,
    )
    seen = json.loads(result.stdout)

    everything = {
        "links": [False] * 3,
        "groups": [False] * 2,
        "noMatch": False,
        "said": "",
        "statusNeverHidden": True,
    }
    assert seen["start"] == everything
    # With matches the status region says how many products match (Story 4.2, NFR-11): the
    # singular and the plural come from the server's templates, with the number in the plural.
    assert seen["name"] == {
        "links": [False, True, True],
        "groups": [False, True],
        "noMatch": False,
        "said": "1 produkt passer søket.",
        "statusNeverHidden": True,
    }
    assert seen["several"]["said"] == "3 produkter passer søket."
    assert seen["two"]["said"] == "2 produkter passer søket."
    assert seen["blanks"] == everything
    assert seen["serverCount"]["said"] == "tre"
    assert seen["serverCountWritesAtLoad"] == 0
    assert seen["serverCountSame"] == 0
    assert seen["serverCountChanged"] == [1, "2 produkter passer søket."]
    assert seen["upperCase"]["links"] == [True, False, True]
    assert seen["number"]["links"] == [True, False, True]
    assert seen["trimmed"]["links"] == [True, True, False]
    # A number may hold letters, and the search is without regard to case there too.
    assert seen["numberCase"]["links"] == [True, True, False]
    # With no match the message goes into the status region, which is never hidden itself,
    # and it is emptied again when the text matches or is cleared.
    assert seen["none"] == {
        "links": [True] * 3,
        "groups": [True, True],
        "noMatch": True,
        "said": "Ingen produkter passer søket.",
        "statusNeverHidden": True,
    }
    assert seen["cleared"] == everything
    # A page that the server filtered holds every product, so the script can bring back what
    # the search had hidden, and the status follows the text and not the page it started on.
    assert seen["onLoad"]["links"] == [False, True, True]
    assert seen["onLoad"]["groups"] == [False, True]
    assert seen["onLoad"]["noMatch"] is False
    assert seen["broadened"]["links"] == [True, False, True]
    assert seen["broadened"]["noMatch"] is False
    assert seen["broadenedAll"] == everything
    assert seen["serverNoMatch"]["noMatch"] is True
    # The server already filled the region, so the script writes nothing at load and a
    # screen reader is not told the same thing twice.
    assert seen["writesAtLoad"] == 0
    assert seen["serverNoMatchThenMatch"]["noMatch"] is False
    # The status is written when the state changes, not on every key, so that a reader is
    # not told the same thing twice: emptied when the text matches, shown when it does not,
    # and then left alone (the message the server put there at load is not written again).
    assert seen["writes"] == 2
    # A refusing storage on pagehide throws nothing.
    assert seen["leftRefused"] is True
    assert seen["leftBy"] == "33"
    assert seen["keys"] == [
        "false:field",
        "true:/produkter/10007/",
        "true:/produkter/10012/",
        "true:/produkter/10007/",
        "true:field",
        "false:field",
        "false:field",
    ]
    assert seen["skipsHidden"] == [True, "/produkter/10012/"]
    assert seen["saved"] == "120"
    assert seen["restored"] == 120
    assert seen["refused"] == 0
    assert seen["refusedClick"] == 5


# Runs the real app.js against the overview, then a simulated product screen built from the
# same shared store (standing in for the page that the Back button returns to and the page
# it came from): the Safari defect's own repro, driven through LIST_DRIVER_SETUP's build().
PRODUCT_SCREEN_DOES_NOT_SAVE_DRIVER = (
    LIST_DRIVER_SETUP
    + """
const out = {};
let overview = build({});
overview.list.scrollTop = 120;
overview.click();
out.savedByOverview = overview.stored["prognose.list-scroll"];

let detail = build({ store: overview.stored, onProductScreen: true });
detail.list.scrollTop = 0;
detail.leave();
out.afterProductLeaves = detail.stored["prognose.list-scroll"];

let back = build({ store: detail.stored });
out.backScrollTop = back.list.scrollTop;
console.log(JSON.stringify(out));
"""
)


@NEEDS_NODE
def test_the_script_never_saves_the_scroll_position_from_the_product_screen_so_the_overview_keeps_it_after_back():
    """Story 2.11, UX-DR36: the overview's list is scrolled to 120 and a product is opened
    by click, saving 120. The product screen's own sidebar copy is then at a different
    scrollTop (0) when it is left (a simulated `pagehide`); because the product screen never
    registers that listener (`#valgt-produkt` is present), the shared store still holds the
    overview's own value, and a rebuilt overview is restored to it. This is the exact 2026-12-08
    Safari defect: before the fix, leaving the product screen overwrote the store with "0"."""
    result = subprocess.run(
        ["node", "-e", PRODUCT_SCREEN_DOES_NOT_SAVE_DRIVER, finders.find("web/app.js")],
        capture_output=True,
        text=True,
        check=True,
    )
    seen = json.loads(result.stdout)

    assert seen["savedByOverview"] == "120"
    assert seen["afterProductLeaves"] == "120"
    assert seen["backScrollTop"] == 120


# Same shared-store sequence, but the product screen's own sidebar is left by clicking one of
# its own product links (`a.pcard, a.prow`) rather than by `pagehide` -- the click listener is
# the same `rememberScroll()` trigger the overview's own list uses, so it needs the same guard.
PRODUCT_SCREEN_CLICK_DOES_NOT_SAVE_DRIVER = (
    LIST_DRIVER_SETUP
    + """
const out = {};
let overview = build({});
overview.list.scrollTop = 120;
overview.click();
out.savedByOverview = overview.stored["prognose.list-scroll"];

let detail = build({ store: overview.stored, onProductScreen: true });
detail.list.scrollTop = 300;
detail.click();
out.afterProductClicksItsOwnLink = detail.stored["prognose.list-scroll"];

let back = build({ store: detail.stored });
out.backScrollTop = back.list.scrollTop;
console.log(JSON.stringify(out));
"""
)


@NEEDS_NODE
def test_the_script_never_saves_the_scroll_position_when_a_product_link_is_clicked_in_the_product_screens_own_sidebar():
    """Story 2.11, UX-DR36: the product screen's own sidebar list also matches
    `[data-product-list]`, so clicking one of its own product links (`a.pcard`/`a.prow`) fires
    the same click listener the overview's list uses to save the scroll position. Without the
    `#valgt-produkt` guard on that listener too, this would overwrite the overview's saved 120
    with the product screen's own 300 -- the same bug class as the `pagehide` case, via a
    different trigger. With the guard, the shared store and the rebuilt overview keep 120."""
    result = subprocess.run(
        [
            "node",
            "-e",
            PRODUCT_SCREEN_CLICK_DOES_NOT_SAVE_DRIVER,
            finders.find("web/app.js"),
        ],
        capture_output=True,
        text=True,
        check=True,
    )
    seen = json.loads(result.stdout)

    assert seen["savedByOverview"] == "120"
    assert seen["afterProductClicksItsOwnLink"] == "120"
    assert seen["backScrollTop"] == 120


# Same sequence, but explicitly proving the signal does not depend on `[data-chart-frame]`:
# this driver never adds one (document.querySelectorAll always answers `[]`, as it already did
# for every test above), standing in for a product with no sales history
# (`chart_text.no_sales`, so `_chart.html` renders no `data-chart-frame` at all).
NO_SALES_PRODUCT_SCREEN_DRIVER = (
    LIST_DRIVER_SETUP
    + """
const out = {};
let overview = build({});
overview.list.scrollTop = 120;
overview.click();

let detail = build({ store: overview.stored, onProductScreen: true });
out.chartFrameCount = detail.document.querySelectorAll("[data-chart-frame]").length;
detail.list.scrollTop = 0;
detail.leave();
out.afterProductLeaves = detail.stored["prognose.list-scroll"];

let back = build({ store: detail.stored });
out.backScrollTop = back.list.scrollTop;
console.log(JSON.stringify(out));
"""
)


@NEEDS_NODE
def test_the_script_never_saves_the_scroll_position_from_a_no_sales_product_screen():
    """Story 2.11, UX-DR36: a product with no sales history renders no `[data-chart-frame]`
    at all (`_chart.html`'s `{% if chart_text.no_sales %}` branch), so a signal based on
    `chartFrames` could not tell that screen apart from the overview (review loop iteration 1
    found exactly this gap). `#valgt-produkt` does not depend on chart frames, so the overview's
    saved position still survives leaving this screen, proven here with `chartFrameCount == 0`."""
    result = subprocess.run(
        ["node", "-e", NO_SALES_PRODUCT_SCREEN_DRIVER, finders.find("web/app.js")],
        capture_output=True,
        text=True,
        check=True,
    )
    seen = json.loads(result.stdout)

    assert seen["chartFrameCount"] == 0
    assert seen["afterProductLeaves"] == "120"
    assert seen["backScrollTop"] == 120


# Reproduces the 2026-11-29 Chrome-passed chain (.logs/mounia-03/issues.md:196): three
# simulated product screens, each built from the previous one's shared store (standing in for
# "forrige/neste"), each leaving by a simulated `pagehide`, before the overview is rebuilt.
SCROLL_SURVIVES_A_CHAIN_DRIVER = (
    LIST_DRIVER_SETUP
    + """
const out = {};
let overview = build({});
overview.list.scrollTop = 120;
overview.click();

let a = build({ store: overview.stored, onProductScreen: true });
out.aScrollTopAfterRestore = a.list.scrollTop;
a.leave();
let b = build({ store: a.stored, onProductScreen: true });
out.bScrollTopAfterRestore = b.list.scrollTop;
b.leave();
let c = build({ store: b.stored, onProductScreen: true });
out.cScrollTopAfterRestore = c.list.scrollTop;
c.leave();

let back = build({ store: c.stored });
out.backScrollTop = back.list.scrollTop;
console.log(JSON.stringify(out));
"""
)


@NEEDS_NODE
def test_the_scroll_position_survives_a_chain_of_previous_and_next_product_screens():
    """Story 2.11, UX-DR36: the 2026-11-29 Chrome-passed scenario
    (.logs/mounia-03/issues.md:196), "posisjonen holdes etter klikk i listen og etter
    forrige/neste", is not regressed by this fix. Each of the three chained product screens'
    own `restoreScroll()` re-applies the saved 120 to its sidebar before it is left, so removing
    the product screen's write changes nothing the overview reads back at the end."""
    result = subprocess.run(
        ["node", "-e", SCROLL_SURVIVES_A_CHAIN_DRIVER, finders.find("web/app.js")],
        capture_output=True,
        text=True,
        check=True,
    )
    seen = json.loads(result.stdout)

    assert seen["aScrollTopAfterRestore"] == 120
    assert seen["bScrollTopAfterRestore"] == 120
    assert seen["cScrollTopAfterRestore"] == 120
    assert seen["backScrollTop"] == 120


# Reproduces the 2026-12-09 Safari diagnostic logs (review loop iteration 3): the overview
# itself is restored from the back/forward cache with its list's scrollTop already reset to 0
# by the browser, before any script runs; the forced-reload cycle this triggers (app.js:10-15,
# AD-6/NFR-10) then fires the overview's own `pagehide` listener too, on the same cycle.
BFCACHE_RESET_DOES_NOT_SAVE_DRIVER = (
    LIST_DRIVER_SETUP
    + """
const out = {};
let overview = build({});
overview.list.scrollTop = 120;
overview.click();
out.savedByOverview = overview.stored["prognose.list-scroll"];

// The browser itself resets the restored page's nested list to 0 before any script runs.
overview.list.scrollTop = 0;
overview.restoreFromCache();
overview.leave();
out.afterForcedReloadCycle = overview.stored["prognose.list-scroll"];
console.log(JSON.stringify(out));
"""
)


@NEEDS_NODE
def test_the_script_never_saves_a_bfcache_reset_scroll_position_while_a_forced_reload_is_in_flight():
    """Story 2.11, UX-DR36, AD-6, NFR-10 (review loop iteration 3): Safari can restore the
    overview itself from its back/forward cache with the list's scrollTop already reset to 0
    by the browser, before any script runs. The existing forced-reload block (app.js:10-15)
    then fires, and the overview's own `pagehide` registration (the write this spec's own fix
    relies on) runs as part of that same cycle, on a scrollTop the browser itself just zeroed.
    Without `suppressScrollSaveForReload`, the `pagehide` listener would still call
    `rememberScroll()` and overwrite the correct, already-saved 120 with "0" before the
    triggered reload has even completed; with the flag checked at that one call site (not
    inside `rememberScroll()` itself, so the explicit click-to-select save stays unaffected --
    see the test below), the listener skips the call, and 120 survives."""
    result = subprocess.run(
        ["node", "-e", BFCACHE_RESET_DOES_NOT_SAVE_DRIVER, finders.find("web/app.js")],
        capture_output=True,
        text=True,
        check=True,
    )
    seen = json.loads(result.stdout)

    assert seen["savedByOverview"] == "120"
    assert seen["afterForcedReloadCycle"] == "120"


# Proves the gap two reviewers found in review loop iteration 3's first patch: the guard must
# not live inside the shared `rememberScroll()` itself, or it would also suppress the explicit
# click-to-select save (the overview's own click listener) for however long a real bfcache
# reload is pending between `pageshow(persisted: true)` setting the flag and the triggered
# `window.location.reload()` actually unloading the page. The guard now lives only at the
# `pagehide` registration call site (app.js:223-228), so the click handler's own call to
# `rememberScroll()` is unaffected by the flag.
CLICK_DURING_PENDING_RELOAD_SAVES_DRIVER = (
    LIST_DRIVER_SETUP
    + """
const out = {};
let overview = build({});
overview.list.scrollTop = 120;
overview.click();
out.savedByOverview = overview.stored["prognose.list-scroll"];

// A bfcache restore sets the flag and queues a reload that has not unloaded the page yet --
// the real-world window the two reviewers found. A product is then clicked in that window.
overview.restoreFromCache();
overview.list.scrollTop = 200;
overview.click();
out.afterClickDuringPendingReload = overview.stored["prognose.list-scroll"];
console.log(JSON.stringify(out));
"""
)


@NEEDS_NODE
def test_the_script_still_saves_an_explicit_click_while_a_bfcache_reload_is_pending():
    """Story 2.11, UX-DR36 (review loop iteration 3, patch after Code Review): the frozen
    Intent says the explicit click-to-select save is untouched by this fix. `pageshow` with
    `persisted: true` sets `suppressScrollSaveForReload` and queues a reload, but the page is
    not unloaded synchronously -- a product click in that window must still save its scroll
    position. With the flag checked only at the `pagehide` registration (not inside
    `rememberScroll()` itself), the click handler's own save at 200 goes through unaffected."""
    result = subprocess.run(
        [
            "node",
            "-e",
            CLICK_DURING_PENDING_RELOAD_SAVES_DRIVER,
            finders.find("web/app.js"),
        ],
        capture_output=True,
        text=True,
        check=True,
    )
    seen = json.loads(result.stdout)

    assert seen["savedByOverview"] == "120"
    assert seen["afterClickDuringPendingReload"] == "200"


# Directly proves what was previously only reasoned about: the flag has no observable effect
# on the product screen's own leave path, because `#valgt-produkt` already keeps that screen
# from ever registering the `pagehide` listener the flag guards (app.js:223-228), regardless
# of whether a bfcache restore has set the flag there too.
PRODUCT_SCREEN_BFCACHE_RESTORE_HAS_NO_EFFECT_DRIVER = (
    LIST_DRIVER_SETUP
    + """
const out = {};
let overview = build({});
overview.list.scrollTop = 120;
overview.click();
out.savedByOverview = overview.stored["prognose.list-scroll"];

let detail = build({ store: overview.stored, onProductScreen: true });
detail.restoreFromCache();
detail.list.scrollTop = 0;
detail.leave();
out.afterProductScreenBfcacheCycle = detail.stored["prognose.list-scroll"];
console.log(JSON.stringify(out));
"""
)


@NEEDS_NODE
def test_a_bfcache_restore_on_the_product_screen_has_no_effect_either_way():
    """Story 2.11, UX-DR36 (review loop iteration 3): a product screen (`#valgt-produkt`
    present) never registers the `pagehide` listener the flag guards, with or without a
    bfcache restore setting `suppressScrollSaveForReload` there too -- so the shared store is
    unaffected either way, proving directly (not just by reasoning) that the new flag changes
    nothing about the product-screen path."""
    result = subprocess.run(
        [
            "node",
            "-e",
            PRODUCT_SCREEN_BFCACHE_RESTORE_HAS_NO_EFFECT_DRIVER,
            finders.find("web/app.js"),
        ],
        capture_output=True,
        text=True,
        check=True,
    )
    seen = json.loads(result.stdout)

    assert seen["savedByOverview"] == "120"
    assert seen["afterProductScreenBfcacheCycle"] == "120"


# Runs the real app.js against a small fake switch: a form, its box and its button, in a page
# that has them, one whose browser has no requestSubmit, and pages that lack a part of it.
SWITCH_DRIVER = """
const vm = require("vm");
const fs = require("fs");
const source = fs.readFileSync(process.argv[1], "utf8");

function build(options) {
  const listeners = {};
  const out = { submits: 0, plainSubmits: 0 };
  const button = { hidden: false };
  const box = { addEventListener: (name, fn) => { listeners[name] = fn; } };
  const form = {
    querySelector: (selector) => {
      if (selector === "[data-switch-box]") return options.noBox ? null : box;
      if (selector === "[data-switch-save]") return options.noButton ? null : button;
      return null;
    },
    submit() { out.plainSubmits += 1; },
  };
  if (!options.noRequestSubmit) form.requestSubmit = () => { out.submits += 1; };
  const document = {
    querySelectorAll: () => [],
    querySelector: (selector) => (selector === "[data-unusual-switch]" && !options.noForm ? form : null),
  };
  const window = { addEventListener() {}, location: { reload() {} } };
  vm.runInNewContext(source, { window, document });
  out.hiddenAtStart = button.hidden;
  out.listening = typeof listeners.change === "function";
  return { out, toggle: () => listeners.change && listeners.change(), listeners };
}

const result = {};
let page = build({});
result.start = [page.out.hiddenAtStart, page.out.listening];
page.toggle();
page.toggle();
result.toggled = [page.out.submits, page.out.plainSubmits];
page = build({ noRequestSubmit: true });
page.toggle();
result.old = [page.out.submits, page.out.plainSubmits];
result.noButton = (() => { const p = build({ noButton: true }); return [p.out.listening, p.out.hiddenAtStart]; })();
result.noBox = (() => { const p = build({ noBox: true }); return [p.out.listening, p.out.hiddenAtStart]; })();
result.noForm = (() => { const p = build({ noForm: true }); return [p.out.listening, p.out.hiddenAtStart]; })();
console.log(JSON.stringify(result));
"""


@NEEDS_NODE
def test_the_script_hides_the_button_and_sends_the_switch_when_it_is_toggled():
    """AD-11, D-5, UX-DR25 (Story 3.3): with the script the button «Lagre» is hidden and the
    form is sent on every toggle, by requestSubmit where the browser has it and by submit
    where it has not; a page without the form, the box or the button is left alone, so the
    button is never hidden without anything to send the change."""
    result = subprocess.run(
        ["node", "-e", SWITCH_DRIVER, finders.find("web/app.js")],
        capture_output=True,
        text=True,
        check=True,
    )
    seen = json.loads(result.stdout)

    assert seen["start"] == [True, True]
    assert seen["toggled"] == [2, 0]
    assert seen["old"] == [0, 1]
    assert seen["noButton"] == [False, False]
    assert seen["noBox"] == [False, False]
    assert seen["noForm"] == [False, False]


# Runs the real app.js against a minimal document that has a confirmation or not.
CONFIRMATION_DRIVER = """
const vm = require("vm");
const fs = require("fs");
const source = fs.readFileSync(process.argv[1], "utf8");

function run(hasConfirmation) {
  const calls = [];
  const confirmation = {
    setAttribute: (name, value) => calls.push(["set", name, value]),
    focus: () => calls.push(["focus"]),
  };
  const document = {
    querySelectorAll: () => [],
    querySelector: (selector) => (selector === ".confirmation" && hasConfirmation ? confirmation : null),
  };
  vm.runInNewContext(source, { window: { addEventListener() {}, location: { reload() {} } }, document });
  return calls;
}
console.log(JSON.stringify({ shown: run(true), none: run(false) }));
"""


@NEEDS_NODE
def test_the_script_moves_focus_to_the_confirmation_and_only_then():
    """NFR-11, FR-21, UX-DR37, WCAG 2.2 SC 2.4.3 and 4.1.3 (Story 4.2): a page with the
    confirmation gets it focusable by script (tabindex -1, never a tab stop) and focused,
    once and in that order; a page without it, such as a reload that shows it no more, is
    left alone."""
    result = subprocess.run(
        ["node", "-e", CONFIRMATION_DRIVER, finders.find("web/app.js")],
        capture_output=True,
        text=True,
        check=True,
    )
    seen = json.loads(result.stdout)

    assert seen["shown"] == [["set", "tabindex", "-1"], ["focus"]]
    assert seen["none"] == []


def test_the_confirmation_is_not_focusable_without_the_script():
    """NFR-11, AD-11 (Story 4.2): the markup of the confirmation has no tabindex, so without
    the script nothing moves and it is not a tab stop; the script is what makes it focusable
    (the ring is drawn by a rule of its own)."""
    template = REPO_ROOT / "src/web/templates/web/_confirmation.html"

    assert "tabindex" not in template.read_text(encoding="utf-8")
    assert rule(".confirmation:focus") == {
        "outline": "3px solid var(--color-blue)",
        "outline-offset": "2px",
    }


def test_the_texts_of_the_chart_have_a_halo_in_the_colour_they_stand_on():
    """NFR-11, NFR-7, UX-DR26 (finish review of Story 4.2): a gridline, the baseline or the
    sales line must not run through a label, so every chart text is painted over a halo of
    the ground (the panel, or the tint of the forecast area for the labels at the right edge
    and the captions), and the halo is painted under the glyph, which keeps its size."""
    for selector, ground in (
        (".c-label, .c-flabel, .c-value", "var(--color-surface)"),
        (".c-label-area, .c-region, .c-cap", "var(--color-turquoise-tint)"),
    ):
        halo = rule(selector)
        assert halo["paint-order"] == "stroke"
        assert halo["stroke"] == ground
        assert halo["stroke-width"] == "3px"


def contrast(foreground, background):
    """The WCAG 2.2 contrast ratio of two #RRGGBB colours."""

    def luminance(color):
        channels = [int(color[i : i + 2], 16) / 255 for i in (1, 3, 5)]
        r, g, b = (
            value / 12.92 if value <= 0.03928 else ((value + 0.055) / 1.055) ** 2.4
            for value in channels
        )
        return 0.2126 * r + 0.7152 * g + 0.0722 * b

    light, dark = sorted((luminance(foreground), luminance(background)), reverse=True)
    return (light + 0.05) / (dark + 0.05)


def test_the_baseline_and_the_line_of_the_recent_period_meet_3_to_1_on_the_panel():
    """NFR-11, UX-DR26, WCAG 2.2 SC 1.4.11 (finish review of Story 4.2): the axis colour was
    #9AABBD at 2.35:1; it is the field colour now, at least 3:1 on the white panel, and both
    the baseline and the dashed line «Siste 12 uker» are drawn in it. The gridlines stay in
    the border colour, an accepted exception that DESIGN.md states."""
    colors = design_tokens()["colors"]

    assert colors["axis"] == colors["field"] == "#738699"
    assert contrast(colors["axis"], colors["surface"]) >= 3
    assert rule(".c-base")["stroke"] == "var(--color-axis)"
    assert rule(".c-recent")["stroke"] == "var(--color-axis)"
    assert rule(".c-grid")["stroke"] == "var(--color-border)"
    assert contrast(colors["border"], colors["surface"]) < 3
