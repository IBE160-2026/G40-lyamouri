"""Views (AD-11)."""

import logging
from urllib.parse import urlsplit

from django.contrib import auth
from django.contrib.auth.decorators import login_not_required
from django.http import Http404
from django.shortcuts import redirect, render
from django.urls import Resolver404, resolve, reverse
from django.views import csrf
from django.views.decorators.cache import never_cache
from django.views.decorators.http import (
    require_http_methods,
    require_POST,
    require_safe,
)

from explanation import chart as chart_text
from explanation import (
    decision,
    explanation,
    product_list,
    settings_bar,
    week,
    worksheet,
)
from explanation import settings_change as change_texts
from explanation import settings_form as settings_texts
from explanation import trust as trust_texts
from explanation import unusual_switch as switch_texts
from forecasting import display, trust
from forecasting import settings as defaults
from forecasting import settings_change as core_change
from web import chart, company_data, queries
from web import search as product_search
from web import settings_change as pending_change
from web.forms import LoginForm, SettingsForm, UnusualWeeksForm

logger = logging.getLogger("django.security.csrf")

# UX-DR5, UX-DR20: the style name and the shape of each trust label. The shape is
# decoration beside the word.
LABELS = {
    trust.HOY: ("hoy", "circle"),
    trust.MIDDELS: ("middels", "triangle"),
    trust.LAV: ("lav", "square"),
}
# UX-DR24, UX-DR5: the kind of each active warning and its shape. Data problems are red
# and demand patterns amber. A warning without a row here is a KeyError, so a new
# warning is never left out silently.
WARNING_ROWS = {
    trust.STOCKOUT_WEEKS: ("data", "square-outline"),
    trust.UNUSUAL_WEEKS: ("pattern", "triangle"),
    trust.OLD_DATA: ("data", "ring"),
    trust.INSUFFICIENT_DATA: ("data", "ring"),
}

# FR-1: the same message for every failed login, never naming the wrong field.
LOGIN_ERROR = "Feil kundenummer eller passord."


def header_context(company, current, data):
    """What the app header and the settings bar of a logged-in page show (UX-DR14,
    UX-DR15).

    current names the page marked as the current one. The latest data week is derived
    from the company's sales weeks (AD-8) and the settings are the company's; both come
    from the loader's data.
    """
    week = data.latest_week
    return {
        "app_header": {
            "company_name": company.name,
            "latest_week": display.header_week_label(*week) if week else None,
            "current": current,
            "settings_bar": {
                "label": settings_bar.LABEL,
                "values": settings_bar.settings_texts(data.settings),
                "note": settings_bar.SCOPE_NOTE,
                "open_button": settings_texts.OPEN_BUTTON,
            },
        }
    }


def label_context(result):
    """The trust label of a result as the templates place it: its word, style and shape."""
    return {
        "word": trust_texts.LABEL_WORDS[result.confidence_label],
        "kind": LABELS[result.confidence_label][0],
        "shape": LABELS[result.confidence_label][1],
    }


def list_context(data, selected=None, search=""):
    """The product list of a page (FR-24, UX-DR16 to UX-DR19): the groups of R-12 in
    their order, each product joined with its result. The order and the groups come from
    `build_overview` (AD-2); an empty group is not shown. `selected` is the product number
    of the open product screen. `search` marks the products whose number or name does not
    contain it as hidden, in their groups and their order, so that `app.js` always filters
    the company's whole list; a group with no match is hidden too. The group summaries and
    the count still describe the whole company, like the week figures (Story 2.11). A search
    with at least one match also gives the number of matches and its sentence for the status
    region (UX-DR19)."""
    overview = data.overview
    products = {product.product_number: product for product in data.product_list}
    groups = []
    found_count = 0
    for key, numbers in (
        (product_list.ORDER_SOON, overview.order_soon),
        (product_list.WITHOUT_FORECAST, overview.without_forecast),
        (product_list.OTHERS, overview.others),
    ):
        if not numbers:
            continue
        found = {
            number
            for number in numbers
            if product_search.matches(search, number, products[number].name)
        }
        found_count += len(found)
        groups.append(
            {
                "key": key,
                "heading": product_list.HEADINGS[key],
                "summary": product_list.group_summary(
                    key, len(numbers), overview.figures.units_suggested
                ),
                "cards": key != product_list.OTHERS,
                "hidden": not found,
                "items": [
                    {
                        "product": products[number],
                        "result": data.results[number],
                        "selected": number == selected,
                        "hidden": number not in found,
                        "label": label_context(data.results[number]),
                        "reason": trust_texts.card_reason(data.results[number]),
                        "no_forecast_text": trust_texts.list_text(data.results[number]),
                    }
                    for number in numbers
                ],
            }
        )
    return {
        "groups": groups,
        "product_count": product_list.product_count(len(products)),
        "no_data": product_list.NO_DATA,
        "has_products": bool(products),
        "search": search,
        "no_match": bool(search) and bool(products) and found_count == 0,
        "match_count": found_count if search and found_count else None,
        "match_text": (
            product_list.match_count(found_count) if search and found_count else ""
        ),
        "search_max": product_search.MAX_LENGTH,
        "search_texts": {
            "label": week.SEARCH_LABEL,
            "placeholder": week.SEARCH_PLACEHOLDER,
            "no_match": week.NO_MATCH,
            "show_all": week.SHOW_ALL,
            "match_singular": product_list.MATCH_SINGULAR,
            "match_plural": product_list.MATCH_PLURAL,
            "hint_arrows": week.HINT_ARROWS,
            "hint_enter": week.HINT_ENTER,
        },
    }


def week_context(data):
    """«Denne uken» for the right side of the overview (FR-24, UX-DR9, UX-DR32, UX-DR33),
    or None for a company without products, where it is not shown. The button opens the
    first product of the review sequence, and with nothing to review the first product in
    R-12 order (decision 1 of Story 2.11). All counts come from `build_overview` (AD-2)
    and all wording from `explanation/week.py` (AD-4)."""
    if not data.product_list:
        return None
    overview = data.overview
    names = {product.product_number: product.name for product in data.product_list}
    first = (
        overview.review_sequence[0] if overview.review_sequence else overview.order[0]
    )
    iso_year, iso_week = data.latest_week or (None, None)
    return {
        "title": week.TITLE,
        "skip_link": week.SKIP_LINK,
        "lead": week.lead(iso_year, iso_week),
        "steps": [
            {"title": title, "meta": meta, "current": index == 0}
            for index, (title, meta) in enumerate(week.PATH)
        ],
        "figures": week.figures(overview.figures),
        "first": {"number": first, "label": week.start_label(names[first])},
        "legend_title": week.LEGEND_TITLE,
        "legend": [
            {
                "label": {
                    "word": trust_texts.LABEL_WORDS[code],
                    "kind": LABELS[code][0],
                    "shape": LABELS[code][1],
                },
                "condition": condition,
            }
            for code, condition in week.LEGEND
        ],
    }


def review_context(data, product_number):
    """The progress bar and the previous and next links of a product screen (UX-DR34,
    UX-DR35). The progress is the place within «Bestill snart» or «Uten prognose», and
    none for «Øvrige produkter». The links go to the neighbours in R-12 order across all
    groups and never depend on a search."""
    overview = data.overview
    names = {product.product_number: product.name for product in data.product_list}
    progress = None
    for group, numbers in (
        (product_list.ORDER_SOON, overview.order_soon),
        (product_list.WITHOUT_FORECAST, overview.without_forecast),
    ):
        if product_number in numbers:
            progress = week.progress(
                group, numbers.index(product_number) + 1, len(numbers)
            )
    neighbours = overview.neighbours[product_number]
    return {
        "progress": progress,
        "neighbours": {
            "label": week.NEIGHBOUR_LABEL,
            "previous": neighbours.previous
            and {"number": neighbours.previous, "name": names[neighbours.previous]},
            "next": neighbours.next
            and {"number": neighbours.next, "name": names[neighbours.next]},
        },
    }


def chart_captions(texts, geometry):
    """The three scenario captions of the chart with their places; the normal one is bold.
    Without a forecast there are none."""
    if geometry is None or geometry.forecast is None:
        return []
    return [
        {"text": text, "y": y, "normal": index == 1}
        for index, (text, y) in enumerate(
            zip(texts.captions, geometry.forecast.caption_y, strict=True)
        )
    ]


def unusual_switch_context(request, settings):
    """The switch below the chart (FR-21, UX-DR25): the company's setting, its texts and the
    page the change returns to, which is this page with its query (AD-10)."""
    included = settings.unusual_weeks_included
    texts = switch_texts.switch_texts(included)
    return {
        "unusual_switch": {
            "included": included,
            "state": texts.state,
            "action": texts.action,
            "scope": texts.scope,
            "save": texts.save,
            "name": texts.name,
            "next": request.get_full_path(),
            "value_included": settings_texts.INCLUDED,
            "value_excluded": settings_texts.EXCLUDED,
        }
    }


def confirmation_context(request, data, product_number=None):
    """The confirmation of a settings change at the top of the product area (FR-21,
    UX-DR37), or nothing. It is shown once: the settings from before the save are taken out
    of the session by the first overview or product page that is read (GET) after it, and
    are shown only if that is the page the save returned to. From a product screen the
    product's result before and after is compared by the core and worded by `explanation/`
    (AD-2, AD-4); from a page without a product only the sentence is shown. Nothing but
    the settings from before the save is kept, so no result is stored."""
    if request.method != "GET":
        return {}
    before = pending_change.take(request.session, request.path)
    if before is None:
        return {}
    if product_number is None:
        text = change_texts.confirmation(
            core_change.changed_settings(before, data.settings)
        )
    else:
        previous = company_data.result_with(data, product_number, before)
        change = core_change.describe_settings_change(
            previous, data.results[product_number]
        )
        text = change_texts.confirmation(change.changed, change.values)
    return {"confirmation": {"sentence": text.sentence, "lines": text.lines}}


@login_not_required
@require_http_methods(["GET", "HEAD", "POST"])
def login(request):
    """Innlogging at / (FR-1, AD-6, AD-10). A login is followed by a redirect."""
    if request.method != "POST":
        if request.user.is_authenticated:
            return redirect("products")
        return render(request, "web/login.html")

    form = LoginForm(request.POST)
    company = None
    if form.is_valid():
        company = auth.authenticate(
            request,
            customer_number=form.cleaned_data["customer_number"],
            password=form.cleaned_data["password"],
        )
    if company is None:
        # The customer number is kept and the password is never sent back.
        return render(
            request,
            "web/login.html",
            {
                "error": LOGIN_ERROR,
                "customer_number": request.POST.get("customer_number", ""),
            },
        )
    auth.login(request, company)
    return redirect("products")


@require_POST
def logout(request):
    """Ends the session and opens Innlogging (FR-1, AD-6, AD-10). A GET gives 405."""
    auth.logout(request)
    return redirect("login")


@never_cache
@require_safe
def product_overview(request):
    """The product overview at /produkter/ (FR-2, FR-24, UX-DR9, UX-DR19): «Denne uken»
    with the company's own products in the groups of R-12 beside it. `?sok=` keeps only
    the products that match, and nothing else on the page changes."""
    company = request.user
    data = company_data.load_company_data(company)
    context = header_context(company, "products", data)
    context.update(
        list_context(data, search=product_search.search_text(request.GET.get("sok")))
    )
    context["week"] = week_context(data)
    context.update(confirmation_context(request, data))
    return render(request, "web/products.html", context)


@never_cache
@require_safe
def product_screen(request, product_number):
    """The product screen at /produkter/<varenummer>/ (FR-2, FR-11, FR-19, FR-25, FR-35).

    A product number that the company does not have, another company's included, gives
    the page of an unknown address (AD-7).
    """
    company = request.user
    data = company_data.load_company_data(company)
    result = data.results.get(product_number)
    if result is None:
        raise Http404
    product = next(p for p in data.product_list if p.product_number == product_number)
    # Without a sales week there is no forecast, and no text then needs the week.
    iso_year, iso_week = data.latest_week or (None, None)
    texts = chart_text.chart_texts(result, product.name, iso_year, iso_week)
    geometry = chart.chart_geometry(result, texts.axis_history, texts.axis_forecast)
    context = header_context(company, "products", data)
    context.update(list_context(data, product_number))
    context.update(review_context(data, product_number))
    context.update(confirmation_context(request, data, product_number))
    context.update(unusual_switch_context(request, data.settings))
    context.update(
        {
            "product": product,
            "result": result,
            "label": label_context(result),
            "reason": trust_texts.confidence_reason(result),
            "decision": decision.decision_texts(result, iso_year, iso_week),
            "chart_text": texts,
            "chart": geometry,
            "chart_captions": chart_captions(texts, geometry),
            "sheet": worksheet.worksheet_texts(result, iso_year, iso_week),
            "explanation": explanation.explanation_text(result, iso_year, iso_week),
            "warnings": [
                {
                    "text": warning.text,
                    "kind": WARNING_ROWS[warning.code][0],
                    "shape": WARNING_ROWS[warning.code][1],
                }
                for warning in trust_texts.warning_texts(result, iso_year, iso_week)
            ],
        }
    )
    return render(request, "web/product.html", context)


# The pages that Innstillinger may return to: the product overview and a product screen.
RETURN_PAGES = {"products", "product"}


def return_path(raw):
    """The page that Innstillinger returns to (AD-10): `raw` if it is a path in the app that
    leads to the product overview or a product screen, with its query, otherwise the product
    overview. An address outside the app, a path that starts with two slashes or holds a
    backslash or a control character, and Innstillinger itself all give the overview."""
    overview = reverse("products")
    if not raw or len(raw) > 2000:
        return overview
    if any(ord(char) < 32 or char == "\\" for char in raw) or raw.startswith("//"):
        return overview
    try:
        parts = urlsplit(raw)
    except ValueError:
        # For example «http://[», which is no address at all.
        return overview
    if parts.scheme or parts.netloc or not parts.path.startswith("/"):
        return overview
    try:
        match = resolve(parts.path)
    except Resolver404:
        return overview
    if match.url_name not in RETURN_PAGES:
        return overview
    # The path and the query only: a fragment is not sent to the server and is dropped.
    return parts.path + (f"?{parts.query}" if parts.query else "")


def settings_values(settings):
    """The saved settings as the fields show them: a decimal comma, no unit (AD-3)."""
    return {
        settings_texts.WINDOW: display.whole_number(settings.window),
        settings_texts.SMOOTHING_FACTOR: display.one_decimal(settings.smoothing_factor),
        settings_texts.SCENARIO_PERCENTAGE: display.whole_number(
            settings.scenario_percentage
        ),
        settings_texts.SAFETY_MARGIN: display.whole_number(settings.safety_margin),
    }


def first_error(form, name):
    """The refusal of a field, or None."""
    errors = form.errors.get(name) if form is not None else None
    return errors[0] if errors else None


def settings_form_context(settings, back, post=None, form=None):
    """The fields of Innstillinger (UX-DR11, UX-DR38): the saved values, or what the user
    typed when the form was refused, with each refusal above its field. Which method is
    selected decides which of the window and the smoothing factor is disabled, and a
    disabled field always shows its saved value (FR-20)."""
    saved = settings_values(settings)
    method = post.get("method") if post is not None else None
    if method not in defaults.METHODS:
        method = settings.method
    unusual = post.get("unusual_weeks") if post is not None else None
    if unusual not in (settings_texts.INCLUDED, settings_texts.EXCLUDED):
        unusual = (
            settings_texts.INCLUDED
            if settings.unusual_weeks_included
            else settings_texts.EXCLUDED
        )
    numbers = []
    focus = None
    for name in (
        settings_texts.WINDOW,
        settings_texts.SMOOTHING_FACTOR,
        settings_texts.SCENARIO_PERCENTAGE,
        settings_texts.SAFETY_MARGIN,
    ):
        used_by = settings_texts.USED_BY.get(name, "")
        disabled = bool(used_by) and used_by != method
        typed = post is not None and not disabled and name in post
        error = first_error(form, name)
        # The first refused field gets the focus, so a keyboard or screen-reader user lands on
        # the first problem when the form is shown again (WCAG 2.2 SC 3.3.1).
        autofocus = bool(error) and focus is None
        focus = focus or (name if error else None)
        numbers.append(
            {
                "name": name,
                "label": settings_texts.LABELS[name],
                "unit": settings_texts.UNITS.get(name, ""),
                "range": settings_texts.range_hint(name),
                "value": post[name] if typed else saved[name],
                "error": error,
                "autofocus": autofocus,
                "used_by": used_by,
                "disabled": disabled,
                "not_in_use": settings_texts.NOT_IN_USE.get(name, ""),
            }
        )
    return {
        "texts": {
            "title": settings_texts.TITLE,
            "scope": settings_bar.SCOPE_NOTE,
            "save": settings_texts.SAVE,
            "cancel": settings_texts.CANCEL,
        },
        "method": {
            "label": settings_texts.METHOD_LABEL,
            "error": first_error(form, "method"),
            "options": [
                {"value": value, "label": label, "checked": value == method}
                for value, label in settings_texts.METHOD_OPTIONS
            ],
        },
        "numbers": numbers,
        "unusual": {
            "label": settings_texts.UNUSUAL_LABEL,
            "error": first_error(form, "unusual_weeks"),
            "options": [
                {"value": value, "label": label, "checked": value == unusual}
                for value, label in settings_texts.UNUSUAL_OPTIONS
            ],
        },
        "back": back,
    }


@never_cache
@require_http_methods(["GET", "HEAD", "POST"])
def settings_page(request):
    """Innstillinger at /innstillinger/ (FR-20, FR-22, AD-7, AD-9, AD-10, UX-DR11).

    The page and the POST read and change only the logged-in company's settings. A valid
    POST is saved and followed by a redirect to the page the user came from (`fra` in the
    address, `next` in the form); a refused one saves nothing and shows the form again
    with what was typed, so the saved settings and the settings bar stay as they were.
    """
    company = request.user
    header = company_data.load_header_data(company)
    posting = request.method == "POST"
    back = return_path(request.POST.get("next") if posting else request.GET.get("fra"))
    form = None
    if posting:
        form = SettingsForm(request.POST)
        if form.is_valid():
            values = form.cleaned_data
            queries.save_settings(
                company,
                method=values["method"],
                unusual_weeks_included=values["unusual_weeks"],
                window=values["window"],
                smoothing_factor=values["smoothing_factor"],
                scenario_percentage=values["scenario_percentage"],
                safety_margin=values["safety_margin"],
            )
            # The confirmation on the page the user returns to compares with the settings
            # from before the save; a save that fails leaves no note (FR-21).
            pending_change.remember(
                request.session, header.settings, urlsplit(back).path
            )
            return redirect(back)
    context = header_context(company, "settings", header)
    context.update(
        settings_form_context(
            header.settings,
            back,
            post=request.POST if form is not None else None,
            form=form,
        )
    )
    return render(request, "web/settings.html", context)


@never_cache
@require_POST
def unusual_weeks_switch(request):
    """The switch below the chart at /innstillinger/uvanlige-uker/ (FR-21, AD-7, AD-10,
    UX-DR25).

    Only the logged-in company's setting «Uvanlige uker» is saved, to the state the form sent,
    and the user returns to the page they came from (`next`) with the confirmation of Story 3.2.
    A missing or unknown choice saves nothing: the page then says that no setting changed.
    """
    company = request.user
    header = company_data.load_header_data(company)
    back = return_path(request.POST.get("next"))
    form = UnusualWeeksForm(request.POST)
    if form.is_valid():
        queries.save_unusual_weeks(company, form.cleaned_data["unusual_weeks"])
    # The note holds the settings from before, so that a repeated or refused submit says that
    # nothing changed (Story 3.2).
    pending_change.remember(request.session, header.settings, urlsplit(back).path)
    return redirect(back)


def csrf_failure(request, reason=""):
    """The 403 page for a failed CSRF check, except where the answer is already known (NFR-10).

    Logging in rotates the CSRF token, so every login form that was open before
    the login fails the check afterwards: a second POST of the same form, and
    an old form that Back brings up after a logout. For a visitor who is logged
    in, the login form gets the result of the first login, the product
    overview. A POST from a visitor who is not logged in gets the login page,
    with a fresh form, as every page does without a login. Only a logged-in
    visitor's other forms, such as the logout, get the expired-form page. A
    failed check never logs anybody in or out, so another site cannot use these
    redirects.
    """
    if request.method == "POST":
        target = None
        if not request.user.is_authenticated:
            target = "login"
        elif request.path == reverse("login"):
            target = "products"
        if target:
            # Django logs a refusal only when the answer is a 403, so log it here.
            logger.warning("Forbidden (%s): %s", reason, request.path)
            return redirect(target)
    return csrf.csrf_failure(request, reason=reason)
