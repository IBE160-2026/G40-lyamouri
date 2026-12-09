"""The README follows the repository (Story 4.1; DR-1, DR-2, NFR-1, NFR-2, NFR-4, SM-2).

A README gap is a README defect, so these tests read the README as text and compare each claim
that the repository can settle: every link and anchor, the folder list, the commands, the
logins, the versions, the table of test products (against the workbook, `data/README.md`, the
seed files and the core), the values in «Prøv selv» (against the workbook and the rendered
pages) and the absence of personal data. No expected number is typed here: the workbook, the
seed files, the core and the pages give them. A page is read through the element that holds a
value, never searched whole, and no test depends on the clock.
"""

import html as html_module
import json
import re
import shutil
import subprocess
from pathlib import Path
from urllib.parse import unquote

import answer_key
import answer_key_reader as reader
import pytest
from django.core.management import get_commands
from django.test import Client
from test_settings_bar import bar_of
from test_trust_seed import RESULTS

from explanation import settings_bar
from forecasting import display
from forecasting.settings import ForecastSettings
from prognose import env
from web.models import Company

REPO_ROOT = Path(__file__).resolve().parents[1]
README = REPO_ROOT / "README.md"
TEXT = README.read_text(encoding="utf-8")
DATA_README = (REPO_ROOT / "data/README.md").read_text(encoding="utf-8")
SPINE = (
    REPO_ROOT
    / "_bmad-output/planning-artifacts/architecture/architecture-G40-lyamouri-2026-11-17"
    / "ARCHITECTURE-SPINE.md"
)
SEED_FILES = {"A": "testbedrift-a.json", "B": "testbedrift-b.json"}
# The names that the product tables use for the warnings of the core and the workbook.
WARNING_NAMES = {
    "stockout_weeks": "utsolgte uker",
    "unusual_weeks": "uvanlige uker",
    "level_shift": "nytt nivå",
    "old_data": "gamle data",
    "insufficient_data": "for få data",
}
# DR-1 gives the order: the sections after the top of the README.
SECTIONS = [
    "Hva Prognose er og hvem det er for",
    "Avgrensning",
    "Nøkler og hemmeligheter",
    "Dette trenger du",
    "Oppsett",
    "Testbedrifter",
    "Prøv selv",
    "Testproduktene",
    "Tester",
    "Testede skjermer og nettlesere",
    "Mapper og dokumenter",
    "Åpne punkter",
    "Begrensninger",
    "Medlemmer",
]


def outside_code(text):
    """The text without fenced code blocks and inline code, which hold example links."""
    return re.sub(r"`[^`\n]*`", "", re.sub(r"```.*?```", "", text, flags=re.DOTALL))


def slug(heading):
    """The anchor that GitHub makes of a heading: lower case, punctuation removed, spaces
    as hyphens."""
    return re.sub(r"[^\w\- ]", "", heading.strip().lower()).replace(" ", "-")


def headings(text, level=None):
    """The headings of a Markdown text outside code blocks, as (level, text)."""
    found = re.findall(
        r"^(#{1,6}) (.+)$",
        re.sub(r"```.*?```", "", text, flags=re.DOTALL),
        re.MULTILINE,
    )
    return [
        (len(marks), title) for marks, title in found if level in (None, len(marks))
    ]


def anchors_of(text):
    """Every anchor of a text, with GitHub's -1, -2 suffix for a repeated heading."""
    seen, anchors = {}, set()
    for _, title in headings(text):
        base = slug(title)
        count = seen.get(base, 0)
        anchors.add(base if count == 0 else f"{base}-{count}")
        seen[base] = count + 1
    return anchors


def section(title, text=TEXT):
    """The body of a level-2 section, up to the next level-2 heading."""
    return text.split(f"\n## {title}\n", 1)[1].split("\n## ", 1)[0]


def top_of_readme():
    return TEXT.split("\n## ", 1)[0]


def code_blocks(text):
    return [
        block.splitlines() for block in re.findall(r"```\n(.*?)\n```", text, re.DOTALL)
    ]


def table_rows(text):
    """The cells of each row of every table in a text, without the header and the rule."""
    rows = []
    for line in text.splitlines():
        if line.startswith("|") and not re.fullmatch(r"\|[-| ]+\|", line):
            rows.append([cell.strip() for cell in line.strip("|").split("|")])
    return rows


def tables(text):
    """The tables of a text, each as its data rows (the header row is left out)."""
    found, current = [], []
    for line in text.splitlines():
        if line.startswith("|"):
            current.append(line)
        elif current:
            found.append(current)
            current = []
    if current:
        found.append(current)
    return [table_rows("\n".join(lines))[1:] for lines in found]


def plain(html):
    """The text of an HTML fragment: no tags, entities decoded, one space between words."""
    text = re.sub(r"<(style|script|svg).*?</\1>", "", html, flags=re.DOTALL)
    text = html_module.unescape(re.sub(r"<[^>]+>", " ", text))
    return " ".join(text.replace("\xa0", " ").split())


def tracked_top_level():
    """The names at the top of the repository that Git tracks."""
    if shutil.which("git") is None or not (REPO_ROOT / ".git").exists():
        pytest.skip("needs git and a clone")
    listed = subprocess.run(
        ["git", "ls-files", "-z"],
        cwd=REPO_ROOT,
        capture_output=True,
        text=True,
        check=True,
    ).stdout.split("\0")
    return {name.split("/", 1)[0] for name in listed if name}


# Links, anchors and images.


def readme_links():
    return re.findall(r"!?\[[^\]]*\]\(([^)\s]+)\)", outside_code(TEXT))


def test_every_relative_link_and_anchor_in_the_readme_resolves():
    """DR-1, DR-2: a link goes to a file or a folder of the repository, an anchor to a heading
    of the file it names, and no link goes through a symbolic link (docs/DESIGN.md is one)."""
    broken = []
    links = readme_links()
    for link in links:
        if re.match(r"[a-z]+://", link):
            continue
        target, _, fragment = unquote(link).partition("#")
        path = (README.parent / target) if target else README
        if not path.exists():
            broken.append(f"{link}: no such file or folder")
            continue
        if any(
            p.is_symlink()
            for p in [path, *path.parents]
            if README.parent in p.parents or p == path
        ):
            broken.append(f"{link}: goes through a symbolic link")
        if fragment and (
            path.suffix != ".md"
            or fragment not in anchors_of(path.read_text(encoding="utf-8"))
        ):
            broken.append(f"{link}: no heading {fragment!r}")

    assert links
    assert broken == []


def test_every_external_link_in_the_readme_is_https():
    """NFR-3: the README links to no page over plain HTTP."""
    assert [
        link
        for link in readme_links()
        if re.match(r"[a-z]+://", link) and not link.startswith("https://")
    ] == []


def test_the_screenshots_are_small_png_files_with_alt_text_and_nothing_else_is_there():
    """DR-1: the login page, the product overview and the product screen, each with alt text.
    Each file stays under 300 KB, and the folder holds only the files that the README shows
    (a hidden file such as the Finder's .DS_Store, which Git ignores, is left out)."""
    images = re.findall(r"!\[([^\]]*)\]\(([^)\s]+)\)", TEXT)
    folder = REPO_ROOT / "docs/skjermbilder"

    assert len(images) == 3
    for alt, link in images:
        path = README.parent / link
        assert len(alt.split()) >= 5, link
        assert path.parent == folder
        assert path.read_bytes()[:8] == b"\x89PNG\r\n\x1a\n"
        assert path.stat().st_size < 300_000, link
    assert sorted(
        p.name for p in folder.iterdir() if not p.name.startswith(".")
    ) == sorted(Path(link).name for _, link in images)


# The top and the order of the sections.


def test_the_top_has_the_commands_the_login_link_and_the_publishing_note():
    """DR-1, DR-10: right under the title, the five commands of the spine from the clone to a
    logged-in company, a link to the logins, and that version 1 is not published with the
    teacher's clarification as the reason."""
    row = next(
        line
        for line in SPINE.read_text(encoding="utf-8").splitlines()
        if line.startswith("| Commands |")
    )
    commands = [
        command
        for command in re.findall(r"`([^`]+)`", row)
        if command.startswith(("docker", "uv sync", "uv run python"))
    ][:5]
    top = top_of_readme()

    assert TEXT.startswith("# Prognose\n")
    assert commands[0] == "docker compose up -d --wait"
    assert commands in code_blocks(top)
    assert ["git clone https://github.com/IBE160-2026/G40-lyamouri.git"] == [
        line for block in code_blocks(top) for line in block if line.startswith("git ")
    ][:1]
    assert "](#testbedrifter)" in top
    assert "ikke publisert" in top
    assert "avklaring-publisering-2026-11-19.md" in top


def test_the_top_tells_the_reader_to_open_docker_desktop_and_wait_for_it_to_run():
    """DR-1: before the commands, the top's Steg 1 tells the reader to open Docker Desktop
    and to wait until it shows it is running."""
    top = top_of_readme()
    step_1 = "**Steg 1.** Åpne programmet Docker Desktop"
    running = "Vent til det viser et grønt ikon og ordet «Running»"
    commands = "docker compose up -d --wait"

    assert step_1 in top
    assert running in top
    assert commands in top
    assert top.index(step_1) < top.index(running) < top.index(commands)


def test_the_top_says_not_to_open_the_browser_before_the_server_prints_its_starting_line():
    """SM-2: the top ties not opening the browser to the literal server startup line, so a
    reader does not open the page before `runserver` is ready."""
    top = top_of_readme()

    assert "Starting development server at" in top
    assert "Åpne ikke nettadressen i nettleseren før den linjen har kommet." in top
    assert top.index("Starting development server at") < top.index(
        "Åpne ikke nettadressen"
    )


def test_the_readme_names_node_linux_and_that_runserver_keeps_the_terminal_busy():
    """D-3, SM-2: a sensor following the README alone should not be surprised that Node.js
    is only needed for six tests, that Linux is not a supported local platform, or that the
    `runserver` window stays busy until Ctrl+C."""
    assert "Node.js" in TEXT
    assert "Node.js trengs ikke for å starte eller bruke selve appen" in TEXT
    assert "Linux støttes ikke for lokal bruk i versjon 1" in TEXT
    assert "er opptatt av den til du trykker Ctrl+C" in TEXT


def test_the_sections_follow_the_order_of_dr_1():
    """DR-1: purpose, scope, keys, prerequisites, setup, logins, «Prøv selv», the product
    table, tests, tested screens, folders, the issue list and the limitations, in that order."""
    assert [title for _, title in headings(TEXT, 2)] == SECTIONS


def test_prøv_selv_has_five_to_ten_numbered_steps():
    """DR-1: 5 to 10 steps that follow UJ-1."""
    steps = [
        int(n) for n in re.findall(r"^(\d+)\. \*\*", section("Prøv selv"), re.MULTILINE)
    ]

    assert 5 <= len(steps) <= 10
    assert steps == list(range(1, len(steps) + 1))


# The commands, the logins and the versions.


def test_every_command_of_the_readme_exists():
    """NFR-1: each `uv run python …` command names a script or a manage.py command that
    exists, and `--reset` is a flag of load_seed."""
    commands = set(re.findall(r"uv run python ([\w./-]+)(?: ([a-z_]+))?", TEXT))
    load_seed = (REPO_ROOT / "src/web/management/commands/load_seed.py").read_text(
        encoding="utf-8"
    )

    assert commands
    for script, subcommand in commands:
        assert (REPO_ROOT / script).is_file(), script
        if script == "src/manage.py":
            assert subcommand in get_commands(), subcommand
    assert "--reset" in load_seed


def test_the_logins_are_the_seed_companies():
    """DR-4: the table of logins names each seed company with its customer number."""
    rows = {
        row[0]: row
        for row in table_rows(section("Testbedrifter"))
        if row[0].startswith("Testbedrift")
    }
    for letter, file_name in SEED_FILES.items():
        company = json.loads(
            (REPO_ROOT / "data/seed" / file_name).read_text(encoding="utf-8")
        )

        assert rows[f"Testbedrift {letter}"][1] == company["customer_number"]
        assert rows[f"Testbedrift {letter}"][0] == company["name"]


def test_the_versions_are_the_ones_of_the_project_files():
    """NFR-1: the minimum uv version, the Python and PostgreSQL versions of the README are
    those of pyproject.toml, `.python-version` and compose.yaml."""
    pyproject = (REPO_ROOT / "pyproject.toml").read_text(encoding="utf-8")
    uv = re.search(r'required-version = ">=([\d.]+)"', pyproject)[1]
    python = (REPO_ROOT / ".python-version").read_text(encoding="utf-8").strip()
    postgres = re.search(
        r"image: postgres:([\d.]+)", (REPO_ROOT / "compose.yaml").read_text("utf-8")
    )[1]
    prerequisites = section("Dette trenger du")

    assert f"| uv | {uv} (" in prerequisites
    assert f"Python {python}" in prerequisites
    assert f"| 18 | {postgres} |" in prerequisites
    assert postgres.startswith("18.")


def test_the_phone_test_starts_the_app_on_the_address_and_not_on_every_interface():
    """AD-13, NFR-3: the README, .env.example and the spine give the same start command, with
    the host of the variable and not 0.0.0.0, and the address of the example is a private one."""
    example = (REPO_ROOT / ".env.example").read_text(encoding="utf-8")
    spine = SPINE.read_text(encoding="utf-8")
    ad_13 = spine.split("### AD-13", 1)[1].split("### AD-14", 1)[0]
    commands = re.findall(
        r"PROGNOSE_LAN_HOST=(\S+) uv run python src/manage.py runserver --insecure (\S+):8000",
        TEXT,
    )
    powershell = re.findall(
        r'\$env:PROGNOSE_LAN_HOST = "(\S+)"` og så `uv run python src/manage.py '
        r"runserver --insecure (\S+):8000",
        TEXT,
    )

    assert commands and powershell
    for host, bound in [*commands, *powershell]:
        assert host == bound
        assert env.allowed_hosts(host)[-1] == host
    assert "0.0.0.0:8000" not in TEXT
    assert "0.0.0.0:8000" not in example
    assert "0.0.0.0:8000" not in ad_13
    assert "runserver --insecure <PROGNOSE_LAN_HOST>:8000" in ad_13
    assert "runserver --insecure <samme adresse>:8000" in example
    assert re.search(
        r"^\| 2026-12-01 \| AD-13: .*<PROGNOSE_LAN_HOST>:8000", spine, re.MULTILINE
    )


# The folders and the documents.


def test_the_folder_list_names_every_top_level_name_that_git_tracks():
    """DR-2: every top-level folder and file has a line, the BMAD and Claude Code folders
    included, and no line names something that is not there."""
    section_text = section("Mapper og dokumenter").split("\nDokumentene:", 1)[0]
    listed = re.findall(r"^- \[`([^`]+)`\]\(([^)]+)\)", section_text, re.MULTILINE)
    names = {name.rstrip("/") for name, _ in listed}

    assert all(name == link for name, link in listed)
    assert names == tracked_top_level() - {"README.md"}
    for name in names:
        assert (REPO_ROOT / name).exists(), name


def test_the_repository_has_no_license_file_and_the_readme_says_so():
    """DR-2: the root holds no license, and the README does not pretend that one exists."""
    top = tracked_top_level()

    assert not [n for n in top if re.match(r"(licen[sc]e|copying)", n, re.IGNORECASE)]
    assert "ingen lisensfil" in section("Mapper og dokumenter")


def test_every_line_of_the_issue_list_has_the_format_the_readme_describes():
    """DR-7: the issue list's lines are `- [ ]` or `- [x]`, a date, a link to a session log and
    the point."""
    lines = (REPO_ROOT / ".logs/mounia-03/issues.md").read_text("utf-8").splitlines()
    items = [line for line in lines if line.startswith("- [")]

    assert items
    assert [
        line
        for line in items
        if not re.match(
            r"- \[[ x]\] \d{4}-\d{2}-\d{2} \[[^\]]+\]\([^)]+\.md\) — ", line
        )
    ] == []
    assert "- [ ] dato [sesjonslogg](lenke) — punktet" in TEXT


# The test products.


def workbook_products():
    """(row of data/README.md's workbook table, workbook product) for each product that the
    README table must hold."""
    body = DATA_README.split("\n## Produktene fra regnearket\n", 1)[1].split(
        "\n## ", 1
    )[0]
    rows = re.findall(
        r"^\| (\d{5}) \| ([^|]+) \| ([AB]) \| ([^|]+) \| ([^|]+) \|$",
        body,
        re.MULTILINE,
    )
    by_name = {p["product"]: p for p in reader.products()}
    return [
        (number, name.strip(), company, by_name[sheet.strip()], examples.strip())
        for number, name, company, sheet, examples in rows
    ]


def rule_cell(examples):
    """The rules of the examples in the workbook's cases, without a repeat, as the README
    writes them («R-1 to R-3» is «R-1 til R-3»)."""
    rules = []
    for example in examples.split(", "):
        case = next(c for c in reader.cases() if c["example"] == example)
        for rule in case["rule"].replace(" to ", " til ").split(", "):
            if rule not in rules:
                rules.append(rule)
    return ", ".join(rules)


def seed_name(number):
    company = json.loads(
        (
            REPO_ROOT / "data/seed" / SEED_FILES["A" if number[0] == "1" else "B"]
        ).read_text(encoding="utf-8")
    )
    (product,) = [p for p in company["products"] if p["product_number"] == number]
    return product["name"]


def warning_cell(warnings):
    return ", ".join(WARNING_NAMES[w] for w in warnings) or "ingen"


def test_the_table_of_workbook_products_matches_the_workbook_and_the_seed_files():
    """DR-1, DR-3, FR-3: each row has the product's name from the seed file, the rules, the
    warnings and the confidence label of the workbook's `products` sheet, and its
    examples, for every product of the table in data/README.md."""
    readme_rows = tables(section("Testproduktene"))[0]
    expected = workbook_products()

    assert re.search(r"De første (\d+) har serie", section("Testproduktene"))[1] == str(
        len(expected)
    )
    assert [row[0] for row in readme_rows] == [e[0] for e in expected]
    for row, (number, name, company, product, examples) in zip(
        readme_rows, expected, strict=True
    ):
        assert row == [
            number,
            seed_name(number),
            company,
            rule_cell(product["examples"]),
            warning_cell(product["warnings"]),
            product["confidence_label"],
            product["examples"],
        ]
        assert name == row[1]
        assert examples == product["examples"]


def patterns():
    """{pattern: product numbers} from the table of patterns in data/README.md."""
    body = DATA_README.split("\n## Mønstrene (FR-3, SM-7)\n", 1)[1].split("\n## ", 1)[0]
    return {
        row[0]: [n.strip() for n in row[1].split(",")]
        for row in table_rows(body)
        if re.fullmatch(r"[\d, ]+", row[1])
    }


def test_the_table_of_generated_products_matches_the_core_and_the_pattern_table():
    """SM-7, FR-19: each row has the name of the seed file, the warnings and the confidence
    label that the core gives with the default settings, and a pattern that
    data/README.md lists for the product."""
    readme_rows = tables(section("Testproduktene"))[1]
    by_number = {product["product_number"]: result for product, result, _ in RESULTS}
    known = patterns()

    assert readme_rows
    assert {row[5] for row in readme_rows} == {"høy", "middels", "lav"}
    for number, name, company, pattern, warnings, label in readme_rows:
        result = by_number[number]

        assert name == seed_name(number)
        assert company == ("A" if number[0] == "1" else "B")
        assert number in known[pattern]
        assert warnings == warning_cell(result.warnings)
        assert label == result.confidence_label


# «Prøv selv»: the values come from the workbook and the rendered pages.


def step(number):
    """The text of one step of «Prøv selv»."""
    body = section("Prøv selv")
    return re.search(
        rf"^{number}\. (.*?)(?=^\d+\. |\n\nUJ-1 har)", body, re.MULTILINE | re.DOTALL
    )[0]


def workbook_case(name):
    (case,) = [c for c in reader.cases() if c["case"] == name]
    return case


def sheet_product(name):
    (product,) = [p for p in reader.products() if p["product"] == name]
    return product


@pytest.fixture
def pages(seeded):
    """The overview and the product screens of Testbedrift A with the default settings."""
    client = Client()
    client.force_login(Company.objects.get(customer_number="1001"))
    return {
        path: client.get(path).content.decode()
        for path in ("/produkter/", "/produkter/10012/")
    }


def test_step_1_names_the_default_settings_the_settings_bar_shows(pages):
    """FR-20, UJ-1: the four texts of the settings bar in the step are the texts that the
    bar of the rendered overview shows with the FR-20 defaults."""
    texts = settings_bar.settings_texts(ForecastSettings())
    bar = plain(bar_of(pages["/produkter/"]))

    texts = [text.replace("\xa0", " ") for text in texts]

    assert [text for text in texts if text not in step(1)] == []
    assert [text for text in texts if text not in bar] == []


def test_step_2_gives_the_figures_of_denne_uken(pages):
    """FR-24, UX-DR46: «Denne uken» of Testbedrift A, as the README states it, is the overview's
    figures and the mockup's."""
    stats = re.search(r'<dl class="stats">(.*?)</dl>', pages["/produkter/"], re.DOTALL)[
        1
    ]
    shown = tuple(re.findall(r"<dt>(?:[^<]*)</dt><dd>(\d+)</dd>", stats))
    stated = re.search(
        r"(\d+) produkter bør bestilles snart, (\d+) enheter er foreslått, "
        r"(\d+) produkt er uten prognose og (\d+) produkter har varsel",
        step(2),
    ).groups()
    mockup = answer_key.mockup_overview()

    assert stated == shown
    assert (int(stated[0]), int(stated[1]), int(stated[2])) == (
        mockup["order_soon"],
        mockup["units"],
        mockup["without_forecast"],
    )


def test_the_alt_texts_of_the_screenshots_give_the_figures_of_steps_2_and_3():
    """DR-1: the figures in the alt texts of the overview and the product screen are the
    figures that steps 2 and 3 state, which the tests above check against the rendered pages."""
    alts = {
        Path(link).name: alt
        for alt, link in re.findall(r"!\[([^\]]*)\]\(([^)\s]+)\)", TEXT)
    }
    overview = re.search(
        r"(\d+) produkter bør bestilles snart, (\d+) enheter foreslått, "
        r"(\d+) produkt uten prognose og (\d+) produkter med varsel",
        alts["produktoversikt.png"],
    ).groups()
    stated = re.search(
        r"(\d+) produkter bør bestilles snart, (\d+) enheter er foreslått, "
        r"(\d+) produkt er uten prognose og (\d+) produkter har varsel",
        step(2),
    ).groups()
    product = alts["produktskjerm-strosand-25-kg.png"]

    assert overview == stated
    assert (
        re.search(r"bestillingsmengde (\d+)", product)[1]
        == (re.search(r"bestillingsmengde (\d+)", step(3))[1])
    )
    assert (
        re.search(r"tillitsmerket (\w+)", product)[1]
        == (re.search(r"tillitsmerket «(\w+)»", step(3))[1])
    )
    assert (
        re.search(r"med (\w+) varsler", product)[1]
        == (re.search(r"og (\w+) varsler", step(3))[1])
    )


def test_step_3_names_the_warnings_the_label_and_the_quantity_of_the_product_screen(
    pages,
):
    """FR-8, FR-19, FR-25, UJ-1 steps 2 and 3: the two warnings of the step are the warnings
    of the rendered product screen of Strøsand 25 kg, in that order, and the label and the
    suggested quantity are the workbook's."""
    page = pages["/produkter/10012/"]
    warnings = [
        plain(text)
        for text in re.findall(
            r'<li class="warning[^"]*">.*?<span>(.*?)</span>', page, re.DOTALL
        )
    ]
    quantity = re.search(r'class="quantity[^"]*">([^<]*)</b>', page)[1]
    product = sheet_product("Strøsand 25 kg")
    text = step(3)

    assert [
        q for q in re.findall(r"«([^»]+)»", text) if q.startswith("Uke ")
    ] == warnings
    assert quantity == str(product["suggested_order_quantity"])
    assert f"bestillingsmengde {quantity}" in text
    assert f"«{product['confidence_label'].capitalize()}»" in text


def test_step_4_gives_the_calculation_line_of_the_page_and_the_workbook_values(pages):
    """FR-35, E1: the calculation line quoted in the step is the one of the rendered product
    screen, and the workbook has the same base forecast and quantity."""
    page = pages["/produkter/10012/"]
    heading = page.index('id="s-calc"')
    line = plain(re.search(r'<p class="calc">(.*?)</p>', page[heading:], re.DOTALL)[1])
    product = sheet_product("Strøsand 25 kg")
    text = step(4)

    assert f"«{line}»" in text
    assert str(product["base_forecast"]).replace(".", ",") in text
    assert f"ender på {product['suggested_order_quantity']}" in text


def test_step_5_gives_the_confirmations_of_the_workbook_for_e8_and_e1():
    """FR-21, UJ-1 step 4, SM-3: «41,0 → 21,3» and back for the E8 product, from the two E8
    rows of the workbook, and «14,3 → 14,3 (uendret)» for Strøsand 25 kg from E1."""
    included = workbook_case("E8 (included)")["base_forecast"]
    excluded = workbook_case("E8 (excluded)")["base_forecast"]
    unchanged = workbook_case("E1")["base_forecast_shown"]
    e8 = next(
        n for n, *_ in workbook_products() if seed_name(n).startswith("Impregnert")
    )
    text = step(5)

    assert (
        f"Grunnprognose: {display.one_decimal(included)} → {display.one_decimal(excluded)}"
        in text
    )
    assert f"{display.one_decimal(excluded)} → {display.one_decimal(included)}" in text
    assert f"{int(included)} og {str(excluded).replace('.', ',')}" in text
    assert f"({e8}, bygd fra eksempel E8)" in text
    assert seed_name(e8) in text
    assert f"{unchanged} → {unchanged} (uendret)" in text


def test_step_6_gives_the_quantity_change_of_the_fr_21_variant_of_the_workbook():
    """FR-21: a safety margin of 50 % moves the suggested quantity of Strøsand 25 kg from the
    workbook's E1-based product to the value of the workbook's variant FR-21 d."""
    before = sheet_product("Strøsand 25 kg")["suggested_order_quantity"]
    variant = workbook_case("FR-21 d")
    text = step(6)

    assert f"sett «Sikkerhetsmargin» til {variant['safety_margin']}" in text
    assert (
        f"«Foreslått bestillingsmengde: {before} → {variant['suggested_order_quantity']}»"
        in text
    )


# Personal data, local paths and secrets.


def test_the_readme_and_env_example_hold_no_personal_data_local_path_or_secret():
    """NFR-4: no e-mail address, local path, token or password-bearing database address in the
    README or .env.example, and not the session secret of this machine."""
    secret = REPO_ROOT / ".secret_key"
    for path in (README, REPO_ROOT / ".env.example"):
        text = path.read_text(encoding="utf-8")

        assert re.findall(r"[\w.+-]+@[\w-]+(?:\.[\w-]+)*\.[A-Za-z]{2,}", text) == [], (
            path.name
        )
        assert re.findall(r"/Users/\w|/home/\w|/private/|/var/folders", text) == []
        assert re.findall(r"[A-Za-z]:\\Users\\(?!<)\w", text) == []
        assert re.findall(r"(?:sk-|ghp_|github_pat_)[A-Za-z0-9_]{16,}", text) == []
        assert re.findall(r"postgres(?:ql)?://[^/\s:@]+:[^@\s]+@", text) == []
        if secret.is_file() and secret.read_text(encoding="utf-8").strip():
            assert secret.read_text(encoding="utf-8").strip() not in text


def test_the_screenshots_hold_no_local_path_or_address():
    """NFR-4: the PNG files carry no local path, host name or e-mail address in their bytes."""
    for path in (REPO_ROOT / "docs/skjermbilder").glob("*.png"):
        data = path.read_bytes()

        assert re.findall(rb"/Users/\w|/home/\w|/private/|/var/folders", data) == []
        assert re.findall(rb"[\w.+-]{3,}@[\w-]{3,}\.[a-z]{2,}", data) == [], path.name


def test_no_tracked_implementation_artifact_holds_a_local_path():
    """NFR-4: no story spec or other file under _bmad-output/implementation-artifacts/ names a
    folder of a user's home directory, a scratchpad or a temporary folder."""
    if shutil.which("git") is None or not (REPO_ROOT / ".git").exists():
        pytest.skip("needs git and a clone")
    listed = subprocess.run(
        ["git", "ls-files", "-z", "_bmad-output/implementation-artifacts/"],
        cwd=REPO_ROOT,
        capture_output=True,
        text=True,
        check=True,
    ).stdout.split("\0")
    named = []
    for name in filter(None, listed):
        text = (REPO_ROOT / name).read_text(encoding="utf-8")
        if re.search(r"/Users/[A-Za-z]|/private/tmp|/var/folders", text):
            named.append(name)

    assert listed != [""]
    assert named == []
