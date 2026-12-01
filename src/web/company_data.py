"""The one loader of a company's forecast data (AD-2, AD-7, NFR-8).

It reads the company's settings, products and sales weeks through `web/queries.py` in a
fixed number of queries, whatever the number of products, calls the core for each product
and builds the overview. The results are never stored (AD-2). Nothing else calculates,
rounds, sorts or groups domain values for a page.
"""

from dataclasses import dataclass
from itertools import groupby
from operator import itemgetter

from forecasting.forecast import forecast_product
from forecasting.overview import build_overview
from forecasting.settings import ForecastSettings
from forecasting.weeks import Week
from web import queries


@dataclass(frozen=True)
class CompanyData:
    """What a page needs of a company: its products, the result of each by product number,
    the overview of the results, the settings in use and the latest data week as an ISO
    year and week, or None when the company has no sales week (AD-8). `weeks` holds the
    sales weeks of each product by product number, so that a result can be calculated again
    with other settings (`result_with`) without another query."""

    product_list: tuple
    results: dict
    overview: object
    settings: ForecastSettings
    latest_week: tuple[int, int] | None
    weeks: dict


@dataclass(frozen=True)
class HeaderData:
    """What the app header and the settings bar need of a company, for a page that shows
    no product: the settings in use and the latest data week (UX-DR14, UX-DR15). Like
    `CompanyData`, it reads the settings row and the sales weeks through `web/queries.py`,
    but it calculates nothing."""

    settings: ForecastSettings
    latest_week: tuple[int, int] | None


def forecast_settings(row):
    """The core's settings from the company's settings row. Without a row, or for what
    the row does not hold, the FR-20 defaults of the core apply (AD-9)."""
    if row is None:
        return ForecastSettings()
    return ForecastSettings(
        method=row.method,
        window=row.window,
        smoothing_factor=row.smoothing_factor,
        unusual_weeks_included=row.unusual_weeks_included,
        scenario_percentage=row.scenario_percentage,
        safety_margin=row.safety_margin,
    )


def load_company_data(company):
    """Read the company's data in four queries and calculate every product."""
    settings = forecast_settings(queries.settings_for_company(company))
    products = tuple(queries.products_for_company(company))
    weeks = {
        product_id: tuple(Week(units, stockout) for _, units, stockout in rows)
        for product_id, rows in groupby(
            queries.sales_weeks_for_company(company), key=itemgetter(0)
        )
    }
    weeks_by_number = {
        product.product_number: weeks.get(product.id, ()) for product in products
    }
    results = {
        product.product_number: forecast_product(
            weeks_by_number[product.product_number], product.stock_on_hand, settings
        )
        for product in products
    }
    # No adjustments until FR-29 (Epic 8).
    return CompanyData(
        product_list=products,
        results=results,
        overview=build_overview(results, {}),
        settings=settings,
        latest_week=queries.latest_data_week(company),
        weeks=weeks_by_number,
    )


def result_with(data, product_number, settings):
    """The result of one product of `data` calculated with other settings: the product's
    weeks and stock are those that were read, so the confirmation of a settings change
    compares the same data before and after (FR-21, AD-2). Nothing is stored."""
    product = next(p for p in data.product_list if p.product_number == product_number)
    return forecast_product(data.weeks[product_number], product.stock_on_hand, settings)


def load_header_data(company):
    """The settings in use and the latest data week of the company, in two queries."""
    return HeaderData(
        settings=forecast_settings(queries.settings_for_company(company)),
        latest_week=queries.latest_data_week(company),
    )
