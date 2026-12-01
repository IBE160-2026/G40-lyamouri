"""Every read of company data (AD-7).

Each function takes the logged-in company first and filters by it, so no page can
reach another company's data. Only load_seed and the migrations touch the tables
in other ways.
"""

from web.models import CompanySettings, Product, SalesWeek


def products_for_company(company):
    """The company's products by product number (FR-2)."""
    return Product.objects.filter(company=company).order_by("product_number")


def latest_data_week(company):
    """The latest ISO year and week among the company's sales weeks, or None.

    It is derived from the data and never stored (AD-8).
    """
    return (
        SalesWeek.objects.filter(product__company=company)
        .order_by("-iso_year", "-iso_week")
        .values_list("iso_year", "iso_week")
        .first()
    )


def settings_for_company(company):
    """The company's settings row, or None when it has none (FR-20)."""
    return CompanySettings.objects.filter(company=company).first()


def sales_weeks_for_company(company):
    """The (product id, units sold, stockout) of every sales week of the company's
    products, by product and position, so one query serves every product (NFR-8)."""
    return (
        SalesWeek.objects.filter(product__company=company)
        .order_by("product_id", "position")
        .values_list("product_id", "units_sold", "stockout")
    )


def save_settings(company, method, unusual_weeks_included, **numbers):
    """Save the company's settings from the settings form (FR-20, FR-22, AD-7).

    `numbers` holds the window, the smoothing factor, the scenario percentage and the
    safety margin; one that is None was not sent and keeps its saved value. The row is
    made with the FR-20 defaults when the company has none, and the seasonal adjustment
    (FR-9) is never touched here.
    """
    values = {
        "method": method,
        "unusual_weeks_included": unusual_weeks_included,
        **{name: value for name, value in numbers.items() if value is not None},
    }
    CompanySettings.objects.update_or_create(company=company, defaults=values)


def save_unusual_weeks(company, included):
    """Save only the company's setting «Uvanlige uker», from the switch below the chart
    (FR-21, AD-7). The other settings keep their saved values, and a company without a row
    gets one with the FR-20 defaults."""
    CompanySettings.objects.update_or_create(
        company=company, defaults={"unusual_weeks_included": included}
    )
