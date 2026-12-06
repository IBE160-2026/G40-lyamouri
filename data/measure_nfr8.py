"""Measure NFR-8 on the server: 50 products of 104 weeks (Forbedring 2, G4; NFR-8, AD-2).

    DATABASE_URL=postgresql://prognose@127.0.0.1:15432/prognose_nfr8 \
        uv run python data/measure_nfr8.py

builds one company with 50 products of 104 weeks in a database of its own, and prints the
median, the lowest and the highest time of Djangos test client for the product overview, a
product screen, and a settings save followed by the reload of the page it returns to. The
target is 2 seconds (NFR-8).

What it measures: the server and the loader, as the test client sees them, with the database
on the same computer. It does not measure the browser, the network, the drawing of the page
or a second user, and a number from it is never a Safari number.

The development database is never touched. The script refuses to run when DATABASE_URL names
the default database, or any database whose name does not start with `prognose_nfr8`, and it
checks the name again before it deletes anything. It creates the database when it is missing,
migrates it, rebuilds the measurement company, and drops the database again at the end unless
--keep is given. The data come from integer arithmetic alone, so every run measures the same
50 products; nothing reads a random generator, and the clock is read only for the durations.
"""

import argparse
import os
import statistics
import sys
import time
from datetime import date, timedelta
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
if str(REPO_ROOT / "src") not in sys.path:
    sys.path.insert(0, str(REPO_ROOT / "src"))

from prognose import env

MEASUREMENT_PREFIX = "prognose_nfr8"
PRODUCTS = 50
WEEKS = 104
# The last week of the data: the week after the seed data of Testbedrift A, as in the product
# screen the examiner sees. Only the position in the history matters to the calculation.
LAST_WEEK = (2026, 45)
REQUESTS = 15
HOST = "127.0.0.1"
TARGET_SECONDS = 2
MEASUREMENT_CUSTOMER = "9001"


def check_database_name(name, host):
    """Stop (SystemExit with the reason) unless `name` is a database made for this
    measurement on this computer: its name starts with `prognose_nfr8`, it is not the
    default database, and the host is one of env.LOCAL_HOSTS."""
    default_name = env.database_config(env.DEFAULT_DATABASE_URL)["NAME"]
    if name == default_name or not name.startswith(MEASUREMENT_PREFIX):
        raise SystemExit(
            f"Stopper: DATABASE_URL peker på databasen «{name}». Målingen kjører bare mot "
            f"en egen database med navn som begynner med {MEASUREMENT_PREFIX}, aldri mot "
            f"utviklingsdatabasen «{default_name}». Sett for eksempel "
            f"DATABASE_URL=postgresql://prognose@127.0.0.1:15432/{MEASUREMENT_PREFIX}."
        )
    if host not in env.LOCAL_HOSTS:
        raise SystemExit(
            f"Stopper: DATABASE_URL peker på verten «{host}». Målingen lager og sletter en "
            f"database og kjører bare mot denne maskinen ({' eller '.join(env.LOCAL_HOSTS)}), "
            "aldri mot en annen server."
        )


def iso_weeks(count):
    """`count` consecutive ISO weeks as (year, week), oldest first, ending at LAST_WEEK."""
    last = date.fromisocalendar(*LAST_WEEK, 1)
    weeks = []
    for back in range(count - 1, -1, -1):
        iso = (last - timedelta(weeks=back)).isocalendar()
        weeks.append((iso.year, iso.week))
    return weeks


def product_rows():
    """The 50 products as (number, name, stock, units sold per week, stockout positions).

    Every shape comes from integers: a level per product, a small weekly swing, a few
    stockout weeks in every fourth product, and one unusually large week in every fifth, so
    that the loader and the core meet all the week kinds of the rules."""
    rows = []
    for index in range(PRODUCTS):
        level = 20 + (index * 37) % 180
        units = [
            max(0, level + (week * 7 + index * 13) % 11 - 5) for week in range(WEEKS)
        ]
        stockouts = (20, 21, 60) if index % 4 == 0 else ()
        for position in stockouts:
            units[position - 1] = 0
        if index % 5 == 0:
            units[89] = level * 3
        rows.append(
            (
                f"{10001 + index}",
                f"Måleprodukt {index + 1}",
                (index * 53) % 400,
                units,
                stockouts,
            )
        )
    return rows


def maintenance_connection(database):
    """A connection to the server's `postgres` database, for creating and dropping the
    measurement database, with the user, host and port of DATABASE_URL."""
    import psycopg

    return psycopg.connect(
        host=database["HOST"],
        port=database["PORT"],
        user=database["USER"],
        password=database["PASSWORD"],
        dbname="postgres",
        autocommit=True,
        connect_timeout=10,
    )


def create_database_if_missing(database):
    from psycopg import sql

    check_database_name(database["NAME"], database["HOST"])
    with maintenance_connection(database) as connection:
        exists = connection.execute(
            "SELECT 1 FROM pg_database WHERE datname = %s", [database["NAME"]]
        ).fetchone()
        if not exists:
            connection.execute(
                sql.SQL("CREATE DATABASE {}").format(sql.Identifier(database["NAME"]))
            )


def drop_database(database):
    from psycopg import sql

    check_database_name(database["NAME"], database["HOST"])
    with maintenance_connection(database) as connection:
        connection.execute(
            sql.SQL("DROP DATABASE IF EXISTS {} WITH (FORCE)").format(
                sql.Identifier(database["NAME"])
            )
        )


def build_company():
    """Rebuild the measurement company: one company, 50 products, 104 weeks each."""
    from django.db import connection

    from web.models import Company

    # The second check of the name, right before the only delete in the script.
    check_database_name(
        connection.settings_dict["NAME"], connection.settings_dict["HOST"]
    )
    Company.objects.all().delete()
    company = Company(customer_number=MEASUREMENT_CUSTOMER, name="Måling NFR-8")
    company.set_unusable_password()
    company.save()
    fill_company(company)
    return company


def fill_company(company):
    """Give the company the 50 products with 104 weeks each. It deletes nothing."""
    from web.models import Product, SalesWeek

    weeks = iso_weeks(WEEKS)
    for number, name, stock, units, stockouts in product_rows():
        product = Product.objects.create(
            company=company, product_number=number, name=name, stock_on_hand=stock
        )
        SalesWeek.objects.bulk_create(
            SalesWeek(
                product=product,
                position=position,
                iso_year=year,
                iso_week=week,
                units_sold=units[position - 1],
                stockout=position in stockouts,
            )
            for position, (year, week) in enumerate(weeks, start=1)
        )


def timed(action):
    """The seconds that `action()` takes, and what it returns."""
    start = time.perf_counter()
    result = action()
    return time.perf_counter() - start, result


def measure(client, numbers):
    """The durations in seconds of each kind of request, REQUESTS of each after one warm-up
    that is not counted, and the number of database queries of one request of each kind."""
    from django.db import connection
    from django.test.utils import CaptureQueriesContext

    from explanation import settings_form as texts
    from forecasting import settings as defaults

    def overview():
        response = client.get("/produkter/")
        assert response.status_code == 200, response.status_code

    def product(round_):
        def run():
            response = client.get(f"/produkter/{numbers[round_ % len(numbers)]}/")
            assert response.status_code == 200, response.status_code

        return run

    def save_and_reload(round_):
        def run():
            response = client.post(
                "/innstillinger/",
                {
                    "method": defaults.MOVING_AVERAGE,
                    "unusual_weeks": texts.INCLUDED,
                    # The window alternates, so that every save really changes a value.
                    "window": str(4 + round_ % 2),
                    "scenario_percentage": str(defaults.SCENARIO_PERCENTAGE.default),
                    "safety_margin": str(defaults.SAFETY_MARGIN.default),
                    "next": "/produkter/",
                },
            )
            assert response.status_code == 302, response.status_code
            reloaded = client.get(response["Location"])
            assert reloaded.status_code == 200, reloaded.status_code

        return run

    kinds = {
        "Oversikten /produkter/": lambda round_: overview,
        "Produktsiden": product,
        "Lagre innstillinger og last siden på nytt": save_and_reload,
    }
    results = {}
    for label, make in kinds.items():
        make(0)()
        with CaptureQueriesContext(connection) as queries:
            make(1)()
        # Counted now: every new request clears Django's query log.
        counted = len(queries)
        seconds = [timed(make(round_))[0] for round_ in range(REQUESTS)]
        results[label] = (seconds, counted)
    return results


def report(results):
    print(f"{'Side':<44}{'median':>10}{'minst':>10}{'størst':>10}{'spørringer':>12}")
    for label, (seconds, queries) in results.items():
        print(
            f"{label:<44}{statistics.median(seconds) * 1000:>7.0f} ms"
            f"{min(seconds) * 1000:>7.0f} ms{max(seconds) * 1000:>7.0f} ms{queries:>12}"
        )
    slowest = max(max(seconds) for seconds, _ in results.values())
    print()
    print(
        f"Største enkeltmåling: {slowest * 1000:.0f} ms. Målet er under "
        f"{TARGET_SECONDS} s (NFR-8): "
        f"{'nådd' if slowest < TARGET_SECONDS else 'IKKE nådd'}."
    )
    print(
        "Dette er tiden til serveren og lasteren med Djangos testklient, "
        f"{REQUESTS} forespørsler per rad etter én oppvarming. Tiden i nettleseren, "
        "nettverket og tegningen av siden er ikke målt."
    )


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument(
        "--keep",
        action="store_true",
        help="La måledatabasen stå igjen i stedet for å slette den til slutt.",
    )
    options = parser.parse_args(argv)

    dotenv = env.read_dotenv(REPO_ROOT / ".env")
    url = (
        env.config_value("DATABASE_URL", os.environ, dotenv) or env.DEFAULT_DATABASE_URL
    )
    database = env.database_config(url)
    check_database_name(database["NAME"], database["HOST"])

    os.environ["DATABASE_URL"] = url
    os.environ.setdefault("DJANGO_SETTINGS_MODULE", "prognose.settings")
    import django
    import psycopg
    from django.core.management import call_command
    from django.db import connections
    from django.test import Client

    django.setup()
    create_database_if_missing(database)
    try:
        call_command("migrate", verbosity=0, interactive=False)
        company = build_company()
        client = Client(HTTP_HOST=HOST)
        client.force_login(company)
        numbers = [number for number, *_ in product_rows()]
        print(
            f"Database {database['NAME']}: 1 bedrift, {PRODUCTS} produkter, "
            f"{PRODUCTS * WEEKS} salgsuker. Python {sys.version.split()[0]}, "
            f"Django {django.get_version()}."
        )
        report(measure(client, numbers))
    finally:
        connections.close_all()
        if not options.keep:
            # A failure here must not replace the error that is already on its way out.
            try:
                drop_database(database)
                print(f"Måledatabasen {database['NAME']} er slettet.")
            except (psycopg.Error, SystemExit) as error:
                print(
                    f"Advarsel: måledatabasen {database['NAME']} er ikke slettet og står "
                    f"igjen på serveren ({type(error).__name__}). Slett den selv.",
                    file=sys.stderr,
                )


if __name__ == "__main__":
    main()
