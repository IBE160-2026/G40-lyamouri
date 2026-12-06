"""Links in the guide documents, the epic status and the NFR-8 measurement script
(Forbedring 2, G4; DR-5, DR-8, NFR-8, NFR-10).

Three things that no other test guards. First, every relative link and anchor of the guide
for the examiner (`docs/README.md`), of `docs/bmad-gjennomforing.md`, of the status table
(`docs/statustabell.md`) and of the open-points list (`.logs/mounia-03/issues.md`) goes to a file, a folder or a heading that exists; the
README has its own test in `test_readme.py`. Second, an epic marked `done` in
`sprint-status.yaml` has only `done` stories. Third, the measurement script of NFR-8 refuses
the default database and any database that is not named for the measurement, before it
connects to anything. No test here reads the clock or the network.
"""

import os
import re
import subprocess
import sys
from pathlib import Path
from urllib.parse import unquote

import measure_nfr8
import pytest

from prognose import env

REPO_ROOT = Path(__file__).resolve().parents[1]
STATUS_FILE = REPO_ROOT / "_bmad-output/implementation-artifacts/sprint-status.yaml"
GUIDE_FILES = (
    "docs/README.md",
    "docs/bmad-gjennomforing.md",
    "docs/statustabell.md",
    ".logs/mounia-03/issues.md",
)


# Links and anchors.


def outside_code(text):
    """The text without fenced code blocks and inline code, which hold example links."""
    return re.sub(r"`[^`\n]*`", "", re.sub(r"```.*?```", "", text, flags=re.DOTALL))


def slug(heading):
    """The anchor that GitHub makes of a heading: lower case, punctuation removed, spaces
    as hyphens."""
    return re.sub(r"[^\w\- ]", "", heading.strip().lower()).replace(" ", "-")


def anchors_of(text):
    """Every anchor of a Markdown text, with GitHub's -1, -2 suffix for a repeated heading."""
    seen, anchors = {}, set()
    without_code = re.sub(r"```.*?```", "", text, flags=re.DOTALL)
    for title in re.findall(r"^#{1,6} (.+)$", without_code, re.MULTILINE):
        base = slug(title)
        count = seen.get(base, 0)
        anchors.add(base if count == 0 else f"{base}-{count}")
        seen[base] = count + 1
    return anchors


def broken_links(relative_path):
    """The relative links of a file that do not resolve, each with the reason. An address
    with a scheme (https:, mailto:) is left out; a link goes to a file or a folder of the
    repository, and an anchor to a heading of the Markdown file that the link names."""
    file = REPO_ROOT / relative_path
    links = re.findall(
        r"!?\[[^\]]*\]\(([^)\s]+)\)", outside_code(file.read_text(encoding="utf-8"))
    )
    broken = []
    for link in links:
        if re.match(r"[a-z]+:", link):
            continue
        target, _, fragment = unquote(link).partition("#")
        path = (file.parent / target) if target else file
        if not path.exists():
            broken.append(f"{link}: no such file or folder")
        elif fragment and (
            path.suffix != ".md"
            or fragment not in anchors_of(path.read_text(encoding="utf-8"))
        ):
            broken.append(f"{link}: no heading {fragment!r}")
    return links, broken


@pytest.mark.parametrize("relative_path", GUIDE_FILES)
def test_every_relative_link_and_anchor_in_the_guide_documents_resolves(relative_path):
    """DR-5: the guide for the examiner, the account of how BMAD was followed, the status
    table and the list of open points link to files, folders and headings that exist."""
    links, broken = broken_links(relative_path)

    assert links
    assert broken == []


def test_the_link_check_finds_a_missing_file_and_a_missing_heading(
    tmp_path, monkeypatch
):
    """DR-5: the check itself works: a link to a missing file and one to a missing heading are
    reported, and an address with a scheme and a link in code are not."""
    (tmp_path / "other.md").write_text("# Real heading\n", encoding="utf-8")
    (tmp_path / "page.md").write_text(
        "[a](other.md#real-heading) [b](nothing.md) [c](other.md#no-such) "
        "[d](https://example.com/x) `[e](gone.md)`\n",
        encoding="utf-8",
    )
    monkeypatch.setattr(sys.modules[__name__], "REPO_ROOT", tmp_path)

    _, broken = broken_links("page.md")

    assert broken == [
        "nothing.md: no such file or folder",
        "other.md#no-such: no heading 'no-such'",
    ]


# The status of the epics.


def development_status():
    """The entries of `development_status` in sprint-status.yaml as (key, value), in order.
    The file is plain `key: value` lines under one key, so no YAML library is needed."""
    entries, inside = [], False
    for line in STATUS_FILE.read_text(encoding="utf-8").splitlines():
        if line.startswith("development_status:"):
            inside = True
        elif inside and (match := re.fullmatch(r"  ([\w-]+): ([\w-]+)\s*", line)):
            entries.append(match.groups())
    return entries


def stories_by_epic():
    """Each epic key with its status and the statuses of its stories. A story key starts
    with the epic number and a hyphen, as `2-4-…`; `epic-N-retrospective` is not a story."""
    epics, stories = {}, {}
    for key, value in development_status():
        if re.fullmatch(r"epic-\d+", key):
            epics[key] = value
        elif re.match(r"\d+-\d+-", key):
            stories.setdefault(f"epic-{key.split('-')[0]}", {})[key] = value
    return epics, stories


def test_the_status_file_is_read_and_has_epics_with_stories():
    """DR-8: the reading itself works: there are epics, and every one has stories."""
    epics, stories = stories_by_epic()

    assert len(epics) >= 4
    assert set(epics) == set(stories)


def test_a_done_epic_has_only_done_stories():
    """DR-8: an epic is `done` only when every one of its stories is `done`."""
    epics, stories = stories_by_epic()

    not_done = {
        epic: sorted(key for key, value in stories[epic].items() if value != "done")
        for epic, status in epics.items()
        if status == "done"
    }

    assert {epic: keys for epic, keys in not_done.items() if keys} == {}
    assert [epic for epic, status in epics.items() if status == "done"]


# The NFR-8 measurement script.


def test_the_script_accepts_only_a_database_named_for_the_measurement():
    """NFR-8: the default database and every name that is not `prognose_nfr8…` are refused,
    and the refusal says why. The default name is read from `env`, not typed here."""
    default_name = env.database_config(env.DEFAULT_DATABASE_URL)["NAME"]

    with pytest.raises(SystemExit) as refused:
        measure_nfr8.check_database_name(default_name, "127.0.0.1")
    assert default_name in str(refused.value)
    for name in ("prognose", "postgres", "test_prognose", "my_prognose_nfr8", ""):
        with pytest.raises(SystemExit):
            measure_nfr8.check_database_name(name, "127.0.0.1")
    for name in ("prognose_nfr8", "prognose_nfr8_2"):
        measure_nfr8.check_database_name(name, "127.0.0.1")
    measure_nfr8.check_database_name("prognose_nfr8", "localhost")


def test_the_script_refuses_a_measurement_database_on_another_server():
    """NFR-8: a name that fits is still refused on a host that is not this computer, since
    the script creates and drops the database; the refusal names the host."""
    for host in ("db.example.com", "192.168.1.20", "", "127.0.0.2"):
        with pytest.raises(SystemExit) as refused:
            measure_nfr8.check_database_name("prognose_nfr8", host)
        assert "verten" in str(refused.value)


def test_the_script_stops_on_the_default_database_before_it_connects():
    """NFR-8: run as a program with the default database URL, it exits with a message that
    names the variable and has not opened a connection (the database may not even run)."""
    environment = {
        **os.environ,
        "DATABASE_URL": env.DEFAULT_DATABASE_URL,
        "PYTHONDONTWRITEBYTECODE": "1",
    }

    run = subprocess.run(
        [sys.executable, "-I", str(REPO_ROOT / "data/measure_nfr8.py")],
        check=False,
        capture_output=True,
        text=True,
        env=environment,
        cwd=REPO_ROOT,
        timeout=60,
    )

    assert run.returncode != 0
    assert "DATABASE_URL" in run.stderr
    assert "prognose_nfr8" in run.stderr
    assert "Traceback" not in run.stderr


def test_the_script_builds_fifty_products_of_104_weeks_that_end_at_one_week():
    """NFR-8: the data of the measurement are 50 products with 104 gapless weeks each, some
    with stockout weeks, built from integers alone, so every run measures the same data."""
    products = measure_nfr8.product_rows()

    assert len(products) == 50
    assert len({number for number, *_ in products}) == 50
    for _, _, stock, units, stockouts in products:
        assert len(units) == 104
        assert stock >= 0
        assert all(unit >= 0 for unit in units)
        assert all(1 <= position <= 104 for position in stockouts)
    assert any(stockouts for *_, stockouts in products)
    assert products == measure_nfr8.product_rows()
    weeks = measure_nfr8.iso_weeks(104)
    assert len(weeks) == 104
    assert len(set(weeks)) == 104
    assert weeks == sorted(weeks)


@pytest.mark.django_db
def test_the_measurement_runs_the_three_requests_against_the_built_data(monkeypatch):
    """NFR-8: the data the script builds give a working overview, product screen and
    settings save with reload, and `measure` reports every row with its query count. It runs
    on pytest's own database with one request per row, so no database is made or dropped
    here; the creation and the drop are the parts of the script that only a real run shows."""
    from django.test import Client

    from web.models import Company, Product, SalesWeek

    monkeypatch.setattr(measure_nfr8, "REQUESTS", 1)
    company = Company.objects.create_user("9001", "x", name="Måling")
    measure_nfr8.fill_company(company)
    numbers = [number for number, *_ in measure_nfr8.product_rows()]
    client = Client(HTTP_HOST=measure_nfr8.HOST)
    client.force_login(company)

    results = measure_nfr8.measure(client, numbers)

    assert Product.objects.filter(company=company).count() == 50
    assert SalesWeek.objects.filter(product__company=company).count() == 50 * 104
    assert list(results) == [
        "Oversikten /produkter/",
        "Produktsiden",
        "Lagre innstillinger og last siden på nytt",
    ]
    for seconds, queries in results.values():
        assert len(seconds) == 1
        assert seconds[0] > 0
        assert queries > 0
