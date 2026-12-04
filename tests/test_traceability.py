"""The process is traceable for the examiner (Story 4.3; DR-5, DR-7, DR-8, D-2, D-10, AG-6, NFR-4).

The examiner reads the history and the process documents and checks that they fit the code. A
document that cannot be checked is a claim, so these tests read the repository as text and
check what a file can settle: the AI steering log has its cases, the status table has its rows
and marks the epics that are not built, every story spec names the requirement it serves,
every test names a requirement, every done story has its saved session, the trace index names
files that exist, and no document holds personal data. What needs Git or GitHub (commit
subjects, review comments, merge commits) is checked by script and recorded in the QA log; it
is not here, because a shallow clone or a missing token would fail it for the wrong reason.

No test uses Git, the network or the clock. A check is a function at module level, and each
check has a test of a small broken input in `tmp_path`, so that a check that cannot fail is
caught. A failure names the file and the item.
"""

import ast
import re
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parents[1]
TESTS_DIR = REPO_ROOT / "tests"
KI_LOG = REPO_ROOT / "docs/ki-styringslogg.md"
STATUS_TABLE = REPO_ROOT / "docs/statustabell.md"
TRACE_INDEX = REPO_ROOT / "docs/sporbarhet.md"
README = REPO_ROOT / "README.md"
ARTIFACTS = REPO_ROOT / "_bmad-output/implementation-artifacts"
SPRINT_STATUS = ARTIFACTS / "sprint-status.yaml"
PRD = (
    REPO_ROOT
    / "_bmad-output/planning-artifacts/prds/prd-G40-lyamouri-2026-11-02/prd.md"
)
LOG_DIR = REPO_ROOT / ".logs/mounia-03"
SESSIONS = LOG_DIR / "sessions"

STATUSES = {"bygd", "delvis bygd", "ikke bygd", "endret"}
PRIORITIES_WITH_A_STORY = {"bør-ha", "kan-ha"}
MIN_KI_CASES = 5
EPICS_WITH_KI_CASES = ("1", "2", "3", "4")

# What a requirement ID looks like: FR-3, FR-17b, NFR-4, DR-5, AD-12, SM-10, UX-DR33, UJ-1, R-8,
# D-10, and the reference examples written E8.
REQUIREMENT_ID = re.compile(
    r"\b(?:FR|NFR|DR|AD|SM|UJ|R|D|AG)-\d+[a-z]?\b|\bUX-DR\d+\b|\bE\d{1,2}\b"
)
# A story spec names the requirement it serves: an FR, an NFR or a DR.
SPEC_REQUIREMENT = re.compile(r"\b(?:FR|NFR|DR)-\d+[a-z]?\b")


# --- helpers that read the files -----------------------------------------------------------


def read(path):
    return Path(path).read_text(encoding="utf-8")


def relative(path):
    path = Path(path)
    try:
        return str(path.relative_to(REPO_ROOT))
    except ValueError:
        return str(path)


STORY_KEY_LINE = re.compile(r"^\s+(\d+)-(\d+)-[a-z0-9-]+:", re.MULTILINE)
STORY_LINE = re.compile(
    r"^\s+(\d+)-(\d+)-([a-z0-9-]+):\s*(\S+)\s*(?:#.*)?$", re.MULTILINE
)


def story_entries(sprint_status_text):
    """Every story line of the sprint status as (epic, story, key, status).

    A trailing YAML comment is allowed. The number of lines parsed must equal the number of
    story keys in the text, whatever their status, so that a line the pattern does not
    understand fails the parse and is not silently left out.
    """
    keys = len(STORY_KEY_LINE.findall(sprint_status_text))
    entries = [
        (m.group(1), m.group(2), f"{m.group(1)}-{m.group(2)}-{m.group(3)}", m.group(4))
        for m in STORY_LINE.finditer(sprint_status_text)
    ]
    assert len(entries) == keys, (
        f"the sprint status has {keys} story keys, but {len(entries)} were parsed"
    )
    return entries


def done_stories(sprint_status_text):
    """The story keys with the status `done`, as (epic, story, key)."""
    return [
        (epic, story, key)
        for epic, story, key, status in story_entries(sprint_status_text)
        if status == "done"
    ]


def epics_not_started(sprint_status_text):
    """The epics whose stories are all `backlog`."""
    stories = {}
    for epic, _story, _key, status in story_entries(sprint_status_text):
        stories.setdefault(epic, []).append(status)
    return sorted(
        epic
        for epic, statuses in stories.items()
        if statuses and all(status == "backlog" for status in statuses)
    )


def test_the_sprint_status_is_read_with_a_trailing_comment_and_never_loses_a_line():
    """AG-6, D-2: a story line with a YAML comment after the status is read; a line that the
    pattern cannot read fails the parse instead of being left out."""
    text = (
        "development_status:\n"
        "  epic-1: in-progress\n"
        "  1-1-a: done # merged\n"
        "  1-2-b: done\n"
        "  5-1-c: backlog  # not started\n"
    )
    assert done_stories(text) == [("1", "1", "1-1-a"), ("1", "2", "1-2-b")]
    assert epics_not_started(text) == ["5"]
    with pytest.raises(AssertionError, match="4 story keys, but 3 were parsed"):
        story_entries(text + "  1-3-d: done and more\n")


# --- the AI steering log (DR-5, SM-8, D-2) -------------------------------------------------


def ki_cases(text):
    """The cases of the AI steering log as (number, heading, fields, body).

    `fields` is a list of (label, content) for each top-level bullet that starts with a bold
    label. The content is the text after the label on its line plus the lines that follow, up
    to the next top-level `- **` bullet or heading.
    """
    parts = re.split(r"^### (\d+)\. (.*)$", text, flags=re.MULTILINE)
    cases = []
    for index in range(1, len(parts), 3):
        number, heading, body = parts[index], parts[index + 1], parts[index + 2]
        # A case ends at the next level-two heading, such as the next phase of the log.
        body = re.split(r"^## ", body, flags=re.MULTILINE)[0]
        fields = []
        for line in body.splitlines():
            bullet = re.match(r"^- \*\*([^*]+?)\*\*(.*)$", line)
            if bullet:
                fields.append([bullet.group(1).strip(), bullet.group(2).strip()])
            elif fields and not line.startswith("#"):
                fields[-1][1] = f"{fields[-1][1]} {line.strip()}".strip()
        cases.append((int(number), heading, [tuple(f) for f in fields], body))
    return cases


def label_problem(fields, start, case_number, name):
    """«has no …» when no label starts with `start`, «has an empty …» when none has content."""
    matching = [content for label, content in fields if label.startswith(start)]
    if not matching:
        return f"case {case_number} has no «{name}»"
    if not any(content.strip() for content in matching):
        return f"case {case_number} has an empty «{name}»"
    return None


def ki_case_problems(cases):
    """What each case lacks: the four fields and a source, each with content, by case number."""
    problems = []
    for number, _heading, fields, _body in cases:
        found = [
            label_problem(fields, "Hva KI foreslo", number, "Hva KI foreslo"),
            label_problem(
                fields, "Hva gruppen bestemte", number, "Hva gruppen bestemte"
            ),
            label_problem(
                fields, "Commit eller pull request", number, "Commit eller pull request"
            ),
        ]
        wrong = label_problem(fields, "Hva som var feil", number, "Hva som var feil")
        why = label_problem(
            fields,
            "Hvorfor det hører hjemme her",
            number,
            "Hvorfor det hører hjemme her",
        )
        if wrong and why:
            found.append(
                f"case {number} has neither «Hva som var feil» nor «Hvorfor det hører hjemme her» with content"
            )
        source = label_problem(fields, "Kilde", number, "Kilde")
        if source:
            found.append(source.replace("«Kilde»", "source («Kilde»)"))
        problems += [problem for problem in found if problem]
    return problems


def ki_epic_problems(cases, epics):
    """The epics with a done story and no case whose heading names a story of the epic."""
    problems = []
    for epic in epics:
        named = re.compile(rf"\b[Ss]tory {epic}\.\d")
        if not any(named.search(heading) for _n, heading, _f, _b in cases):
            problems.append(f"epic {epic} has no case that names one of its stories")
    return problems


def test_the_ki_log_has_at_least_five_cases_and_each_has_its_fields_and_a_source():
    """DR-5, SM-8: every case has what the AI proposed, what was wrong (or why it belongs
    here), what the group decided, the commit or pull request, and a source, each with text."""
    cases = ki_cases(read(KI_LOG))
    assert len(cases) >= MIN_KI_CASES, f"{relative(KI_LOG)} has {len(cases)} cases"
    problems = ki_case_problems(cases)
    assert not problems, f"{relative(KI_LOG)}: " + "; ".join(problems)


def test_a_ki_case_that_lacks_a_field_or_a_source_is_found():
    """DR-5: the check names the case, so a log with a broken case fails; a label with no
    content is found, and text on the lines after a label counts as its content."""
    broken = (
        "### 1. A case\n- **Hva KI foreslo:** a\n- **Hva som var feil:** b\n"
        "- **Hva gruppen bestemte:** c\n- **Commit eller pull request:** d\n"
        "### 2. Another\n- **Hva KI foreslo:** a\n- **Hvorfor det hører hjemme her:** b\n"
        "- **Hva gruppen bestemte:** c\n- **Commit eller pull request:** d\n- **Kilde:** e\n"
        "### 3. Empty\n- **Hva KI foreslo:**\n- **Hva som var feil:** b\n"
        "- **Hva gruppen bestemte:** c\n- **Commit eller pull request:** d\n- **Kilde:**\n\n"
        "- **QA-loggen:** x\n"
        "### 4. Indented\n- **Hva KI foreslo:** a\n- **Hva som var feil under byggingen:**\n"
        "  - the text is on indented lines\n"
        "- **Hva gruppen bestemte:** c\n- **Commit eller pull request:** d\n"
        "- **Kilde:**\n  a source on the next line\n"
    )
    problems = ki_case_problems(ki_cases(broken))
    assert problems == [
        "case 1 has no source («Kilde»)",
        "case 3 has an empty «Hva KI foreslo»",
        "case 3 has an empty source («Kilde»)",
    ]


def test_the_ki_log_has_a_case_for_every_epic_with_a_done_story():
    """DR-5, D-2: an epic with a done story in `sprint-status.yaml` has at least one case
    whose heading names a story of the epic."""
    done = {epic for epic, _story, _key in done_stories(read(SPRINT_STATUS))}
    epics = sorted(done | set(EPICS_WITH_KI_CASES))
    problems = ki_epic_problems(ki_cases(read(KI_LOG)), epics)
    assert not problems, f"{relative(KI_LOG)}: " + "; ".join(problems)


def test_an_epic_without_a_ki_case_is_found():
    """D-2: the check names the epic; a case that only cites a story of another epic in its
    text does not count for that epic."""
    cases = ki_cases(
        "### 1. Story 1.1 case\n- **Hva KI foreslo:** a\n"
        "### 2. A case about the setup\n- **Hva KI foreslo:** see Story 2.3 for it\n"
    )
    assert ki_epic_problems(cases, ["1", "2"]) == [
        "epic 2 has no case that names one of its stories"
    ]


# --- the status table (DR-8, D-2) ----------------------------------------------------------


PRIORITY_WORDS = {"Must": "må-ha", "Should": "bør-ha", "Could": "kan-ha"}
STATUS_COLUMNS = ["Krav", "Navn", "Prioritet", "Status", "Stories", "Tester", "Grunn"]


def prd_requirements(prd_text):
    """The FR list of the PRD §8.5 table as {id: priority}; the file is the source."""
    assert "### 8.5 " in prd_text, "the PRD has no «### 8.5» heading"
    section = (
        prd_text.split("### 8.5 ", 1)[1].split("\n## ", 1)[0].split("\n### ", 1)[0]
    )
    return dict(
        re.findall(
            r"^\| (FR-\d+[a-z]?) \| (Must|Should|Could) \|", section, re.MULTILINE
        )
    )


def status_rows(text):
    """The rows `| FR-… |` and `| DR-10 |` as ({id: dict of the seven columns}, problems).

    A row with another number of cells than seven and an id that appears twice are problems;
    the first row of an id is kept.
    """
    rows, problems = {}, []
    for line in text.splitlines():
        if not re.match(r"\| (FR-\d+[a-z]?|DR-10) \|", line):
            continue
        cells = [cell.strip() for cell in line.strip().strip("|").split(" | ")]
        krav = cells[0]
        if len(cells) != len(STATUS_COLUMNS):
            problems.append(f"{krav} has {len(cells)} cells, not {len(STATUS_COLUMNS)}")
            continue
        if krav in rows:
            problems.append(f"{krav} has more than one row")
            continue
        rows[krav] = dict(zip(STATUS_COLUMNS, cells, strict=True))
    return rows, problems


def defined_tests(tests_dir):
    """The names of every `def test_…` in the Python files under the tests folder."""
    names = set()
    for path in Path(tests_dir).rglob("*.py"):
        names.update(
            re.findall(r"^\s*(?:async )?def (test_\w+)", read(path), re.MULTILINE)
        )
    return names


def blank(value):
    return value.strip() in {"", "–", "-"}


def status_table_problems(table_text, required_ids, priorities, tests, repo_root):
    """Every required row exists once with seven cells, the PRD's priority, status, stories,
    tests that exist and a reason."""
    rows, problems = status_rows(table_text)
    for krav in required_ids:
        row = rows.get(krav)
        if row is None:
            if not any(p.startswith(f"{krav} ") for p in problems):
                problems.append(f"{krav} has no row")
            continue
        status = row["Status"]
        if status not in STATUSES:
            problems.append(
                f"{krav} has the status «{status}», which is not one of {sorted(STATUSES)}"
            )
        if blank(row["Prioritet"]):
            problems.append(f"{krav} has no priority")
        elif (
            krav in priorities and row["Prioritet"] != PRIORITY_WORDS[priorities[krav]]
        ):
            problems.append(
                f"{krav} has the priority «{row['Prioritet']}», but the PRD says {priorities[krav]}"
            )
        # DR-10 has no story on purpose: its story was removed, and the cell says why.
        no_story = blank(row["Stories"]) or row["Stories"].startswith("–")
        if no_story and krav != "DR-10":
            problems.append(f"{krav} has no story")
        if status in {"bygd", "delvis bygd", "endret"} and blank(row["Tester"]):
            problems.append(f"{krav} is «{status}» and names no tests")
        for token in re.findall(r"`([^`]+)`", row["Tester"]):
            if token.startswith("tests/") and token.endswith(".py"):
                if not (Path(repo_root) / token).is_file():
                    problems.append(
                        f"{krav} names the file {token}, which does not exist"
                    )
            elif token.startswith("test_") and token not in tests:
                problems.append(f"{krav} names the test {token}, which does not exist")
        if status in {"delvis bygd", "endret"} and blank(row["Grunn"]):
            problems.append(f"{krav} is «{status}» and has no reason")
        unbuilt_without_reason = status == "ikke bygd" and blank(row["Grunn"])
        if unbuilt_without_reason and (
            row["Prioritet"] not in PRIORITIES_WITH_A_STORY or blank(row["Stories"])
        ):
            problems.append(f"{krav} is «ikke bygd» and has no reason")
    return problems


def test_every_fr_and_dr_10_has_a_complete_row_in_the_status_table():
    """DR-8, D-2: every FR of PRD §8.5 and DR-10 has one row with the PRD's priority; a
    built, partly built or changed row names tests that exist; a partly built, changed or
    unbuilt row has a reason or, for an unbuilt Should or Could item, the story that builds it."""
    priorities = prd_requirements(read(PRD))
    required = [*priorities, "DR-10"]
    assert len(required) > 30, "the PRD §8.5 table was not read"
    problems = status_table_problems(
        read(STATUS_TABLE), required, priorities, defined_tests(TESTS_DIR), REPO_ROOT
    )
    assert not problems, f"{relative(STATUS_TABLE)}: " + "; ".join(problems)


def test_a_missing_or_incomplete_status_row_is_found(tmp_path):
    """DR-8: the check names the requirement; a test or file that does not exist, a priority
    that differs from the PRD, a row with six cells and a duplicate row are each found."""
    (tmp_path / "tests").mkdir()
    (tmp_path / "tests/t.py").write_text("def test_a():\n    pass\n", encoding="utf-8")
    table = (
        "| FR-1 | A | må-ha | bygd | 1.8 | `tests/t.py`: `test_a` | – |\n"
        "| FR-2 | B | må-ha | delvis bygd | 1.8 | `tests/t.py`: `test_b` | – |\n"
        "| FR-3 | C | må-ha | bygd | 1.8 | – | – |\n"
        "| FR-5 | E | bør-ha | ikke bygd | 5.1 | – | – |\n"
        "| FR-6 | F | må-ha | ikke bygd | – | – | – |\n"
        "| FR-7 | G | må-ha | bygd | 1.8 | `tests/missing.py` | – |\n"
        "| FR-8 | H | bør-ha | bygd | 1.8 | `test_a` | – |\n"
        "| FR-9 | I | må-ha | bygd | 1.8 | `test_a` |\n"
        "| FR-1 | A | må-ha | bygd | 1.8 | `test_a` | – |\n"
    )
    priorities = dict.fromkeys(
        ["FR-1", "FR-2", "FR-3", "FR-4", "FR-5", "FR-6", "FR-7", "FR-8", "FR-9"],
        "Must",
    )
    priorities["FR-5"] = "Should"
    problems = status_table_problems(
        table, list(priorities), priorities, defined_tests(tmp_path / "tests"), tmp_path
    )
    assert sorted(problems) == sorted(
        [
            "FR-9 has 6 cells, not 7",
            "FR-1 has more than one row",
            "FR-2 names the test test_b, which does not exist",
            "FR-2 is «delvis bygd» and has no reason",
            "FR-3 is «bygd» and names no tests",
            "FR-4 has no row",
            "FR-6 has no story",
            "FR-6 is «ikke bygd» and has no reason",
            "FR-7 names the file tests/missing.py, which does not exist",
            "FR-8 has the priority «bør-ha», but the PRD says Must",
        ]
    )


def test_a_prd_without_the_priority_table_is_found():
    """DR-8: a PRD without the «### 8.5» heading gives an error that says so."""
    with pytest.raises(AssertionError, match="no «### 8.5» heading"):
        prd_requirements("## 8. Requirements\n")


def expand_fr_list(text):
    """The FR ids in a text, with «FR-31 til FR-34» written out as the four ids."""
    ids = []
    for first, last in re.findall(r"FR-(\d+) til FR-(\d+)", text):
        ids += [f"FR-{n}" for n in range(int(first), int(last) + 1)]
    ids += re.findall(r"FR-\d+[a-z]?\b", re.sub(r"FR-\d+ til FR-\d+", "", text))
    return ids


def unbuilt_epic_problems(table_text, epics, rows, priorities):
    """Each epic whose stories are all backlog has a line `- **Epic N** (…): ikke bygd`, and
    every FR named in its parenthesis exists in the PRD and has the status «ikke bygd»."""
    problems = []
    for epic in epics:
        line = re.search(
            rf"^- \*\*Epic {epic}\*\* \(([^)]*)\): ikke bygd", table_text, re.MULTILINE
        )
        if not line:
            problems.append(
                f"epic {epic} has no line of the form «- **Epic {epic}** (…): ikke bygd»"
            )
            continue
        for fr in expand_fr_list(line.group(1)):
            if fr not in priorities:
                problems.append(f"epic {epic} names {fr}, which is not in the PRD")
            elif rows.get(fr, {}).get("Status") != "ikke bygd":
                problems.append(
                    f"epic {epic} names {fr}, which is not «ikke bygd» in the table"
                )
    return problems


def test_an_epic_that_is_not_built_is_marked_in_the_status_table():
    """DR-8, D-2: each epic whose stories are all `backlog` in `sprint-status.yaml` has a
    line `- **Epic N** (…): ikke bygd`, and each FR in it is «ikke bygd» in the table."""
    epics = epics_not_started(read(SPRINT_STATUS))
    assert epics, (
        "no epic is all backlog, so there is nothing to mark; read the sprint status"
    )
    rows, _problems = status_rows(read(STATUS_TABLE))
    problems = unbuilt_epic_problems(
        read(STATUS_TABLE), epics, rows, prd_requirements(read(PRD))
    )
    assert not problems, f"{relative(STATUS_TABLE)}: " + "; ".join(problems)


def test_an_unbuilt_epic_without_a_line_is_found():
    """D-2: the check names the epic; «ikke bygd» elsewhere on the line, an FR that the PRD
    does not have and an FR that the table calls built are each found."""
    table = (
        "- **Epic 5** (stories 5.1; FR-9 og FR-31 til FR-32): ikke bygd.\n"
        "- **Epic 7** (FR-28, FR-99): ikke bygd.\n"
        "- **Epic 8** (FR-1): ikke bygd.\n"
        "- **Epic 9** (FR-9) er ikke bygd.\n"
    )
    rows = {
        "FR-9": {"Status": "ikke bygd"},
        "FR-31": {"Status": "ikke bygd"},
        "FR-32": {"Status": "ikke bygd"},
        "FR-28": {"Status": "ikke bygd"},
        "FR-1": {"Status": "bygd"},
    }
    priorities = dict.fromkeys(rows, "Should")
    assert unbuilt_epic_problems(
        table, ["5", "6", "7", "8", "9"], rows, priorities
    ) == [
        "epic 6 has no line of the form «- **Epic 6** (…): ikke bygd»",
        "epic 7 names FR-99, which is not in the PRD",
        "epic 8 names FR-1, which is not «ikke bygd» in the table",
        "epic 9 has no line of the form «- **Epic 9** (…): ikke bygd»",
    ]


def test_the_readme_links_the_status_table():
    """DR-8: the README links `docs/statustabell.md`."""
    assert "(docs/statustabell.md" in read(README), (
        f"{relative(README)} does not link the status table"
    )


# --- the story specs (DR-5, DR-7) ----------------------------------------------------------


def spec_problems(spec_files):
    """The spec files that name no FR-n, NFR-n or DR-n."""
    return [
        f"{relative(path)} names no FR-n, NFR-n or DR-n"
        for path in spec_files
        if not SPEC_REQUIREMENT.search(read(path))
    ]


def test_every_story_spec_names_the_requirement_it_serves():
    """DR-5, DR-7: each `spec-<epic>-<story>-*.md` names an FR-n, an NFR-n or a DR-n."""
    specs = sorted(ARTIFACTS.glob("spec-[0-9]*-[0-9]*-*.md"))
    assert len(specs) >= 29, (
        f"only {len(specs)} story specs found in {relative(ARTIFACTS)}"
    )
    problems = spec_problems(specs)
    assert not problems, "; ".join(problems)


def test_a_spec_without_a_requirement_is_found(tmp_path):
    """DR-7: the check names the file."""
    good = tmp_path / "spec-1-1-a.md"
    good.write_text("Serves FR-3.", encoding="utf-8")
    bad = tmp_path / "spec-1-2-b.md"
    bad.write_text("Serves nothing.", encoding="utf-8")
    assert spec_problems([good, bad]) == [f"{bad} names no FR-n, NFR-n or DR-n"]


# --- every test names a requirement (D-10) ------------------------------------------------


FUNCTIONS = (ast.FunctionDef, ast.AsyncFunctionDef)


def functions_without_a_requirement(test_files):
    """The `test_` functions that name no requirement ID.

    What counts is the whole source of the function: its name, its decorators, its docstring,
    its comments and the text of its body, and for a method also the docstring of its class.
    The module docstring does not count. The check is wide on purpose: it asks that an ID
    stands somewhere in the test, not that the docstring names it.
    """
    problems = []
    for path in test_files:
        source = read(path)
        tree = ast.parse(source)
        lines = source.splitlines()

        def check(function, class_text, path=path, lines=lines):
            if not function.name.startswith("test_"):
                return
            start = min([function.lineno, *[d.lineno for d in function.decorator_list]])
            own = "\n".join(lines[start - 1 : function.end_lineno])
            text = f"{own} {class_text}"
            if not REQUIREMENT_ID.search(text):
                problems.append(
                    f"{relative(path)}: {function.name} names no requirement"
                )

        for node in tree.body:
            if isinstance(node, FUNCTIONS):
                check(node, "")
            elif isinstance(node, ast.ClassDef):
                class_text = ast.get_docstring(node) or ""
                for child in node.body:
                    if isinstance(child, FUNCTIONS):
                        check(child, class_text)
    return problems


def test_every_test_names_a_requirement():
    """D-10: each `test_` function, in `tests/` and its subfolders, names an FR-n, NFR-n,
    DR-n, AD-n, SM-n, UX-DR-n, R-n or E-n somewhere in its own source or in its class docstring."""
    files = sorted(TESTS_DIR.rglob("test_*.py"))
    problems = functions_without_a_requirement(files)
    assert not problems, "; ".join(problems)


def test_a_test_without_a_requirement_is_found(tmp_path):
    """D-10: the check names the test; a class docstring covers its methods; an ID in the body
    alone counts (the check is wide on purpose); an async test without an ID is found."""
    file = tmp_path / "test_x.py"
    file.write_text(
        'def test_named():\n    """FR-1: x."""\n\n'
        "def test_unnamed():\n    '''Only prose.'''\n\n"
        "def test_body_only():\n    assert 1 == 1  # NFR-4\n\n"
        "async def test_async_unnamed():\n    pass\n\n"
        "async def test_async_named():\n    '''AD-3.'''\n\n"
        'class TestGroup:\n    """AD-2."""\n\n    def test_inside(self):\n        pass\n',
        encoding="utf-8",
    )
    assert functions_without_a_requirement([file]) == [
        f"{file}: test_unnamed names no requirement",
        f"{file}: test_async_unnamed names no requirement",
    ]


def test_a_test_in_a_subfolder_is_found(tmp_path):
    """D-10: `rglob` reaches the test files of a subfolder."""
    sub = tmp_path / "sub"
    sub.mkdir()
    (sub / "test_y.py").write_text("def test_z():\n    pass\n", encoding="utf-8")
    files = sorted(tmp_path.rglob("test_*.py"))
    assert functions_without_a_requirement(files) == [
        f"{sub / 'test_y.py'}: test_z names no requirement"
    ]


# --- the saved sessions (AG-6, DR-5) ------------------------------------------------------


def session_problems(done, sessions_dir, log_dir):
    """A done story has an export `<epic>-<story>-*.txt` and a session log that names it."""
    problems = []
    for epic, story, _key in done:
        label = f"story {epic}.{story}"
        exports = sorted(Path(sessions_dir).glob(f"{epic}-{story}-*.txt"))
        if not exports:
            problems.append(f"{label} has no export in {sessions_dir}")
            continue
        logs = sorted(Path(log_dir).glob(f"*story-{epic}-{story}-*.md"))
        if not logs:
            problems.append(f"{label} has no session log in {log_dir}")
            continue
        log_text = "\n".join(read(log) for log in logs)
        for export in exports:
            if export.name not in log_text:
                problems.append(
                    f"the session log of {label} does not link {export.name}"
                )
    return problems


def test_every_done_story_has_its_session_export_and_the_session_log_links_it():
    """AG-6, DR-5: a story with the status `done` has an export in `sessions/` and its
    session log names the export."""
    done = done_stories(read(SPRINT_STATUS))
    assert len(done) >= 20, "the done stories were not read from the sprint status"
    problems = session_problems(done, SESSIONS, LOG_DIR)
    assert not problems, "; ".join(problems)


def test_a_story_without_an_export_or_a_link_is_found(tmp_path):
    """AG-6: the check names the story."""
    sessions = tmp_path / "sessions"
    sessions.mkdir()
    (sessions / "1-1-2026-11-21.txt").write_text("x", encoding="utf-8")
    (sessions / "1-2-2026-11-22.txt").write_text("x", encoding="utf-8")
    (tmp_path / "983-2026-11-20-story-1-1-a.md").write_text(
        "[export](sessions/1-1-2026-11-21.txt)", encoding="utf-8"
    )
    (tmp_path / "982-2026-11-22-story-1-2-b.md").write_text("no link", encoding="utf-8")
    done = [("1", "1", "k"), ("1", "2", "k"), ("1", "3", "k")]
    assert session_problems(done, sessions, tmp_path) == [
        "the session log of story 1.2 does not link 1-2-2026-11-22.txt",
        f"story 1.3 has no export in {sessions}",
    ]


def test_the_readme_links_the_logs_the_exports_and_the_issue_list():
    """AG-6, DR-5: the README links the logs, the session exports and the issue list."""
    text = read(README)
    for needle in ("docs/qa-logg.md", "docs/arbeidslogg.md", "docs/ki-styringslogg.md"):
        assert needle in text, f"{relative(README)} does not link {needle}"
    assert ".logs/mounia-03/sessions" in text, (
        f"{relative(README)} does not link the session exports"
    )
    assert ".logs/mounia-03/issues.md" in text, (
        f"{relative(README)} does not link the issue list"
    )


# --- the trace index (DR-5, DR-7, SM-8) ---------------------------------------------------


LINK = re.compile(r"\[[^\]]*\]\(([^)\s]+)\)")
GITHUB = "github.com/IBE160-2026/G40-lyamouri"
TRACE_COLUMNS = (
    9  # story, requirements, spec, PR, merge commit, review, doc PRs, export, log
)


def table_cells(line):
    return [cell.strip() for cell in line.strip().strip("|").split("|")]


def trace_row_problems(story, cells, base, sessions_dir):
    """What one row of the trace index lacks, tied to the row's own story `E.S`."""
    epic, number = story.split(".")
    problems = []
    if len(cells) != TRACE_COLUMNS:
        return [f"row {story} has {len(cells)} cells, not {TRACE_COLUMNS}"]
    _s, _krav, spec, pr, merge, review, _docs, export, log = cells
    spec_targets = [t.split("#")[0] for t in LINK.findall(spec)]
    export_targets = [t.split("#")[0] for t in LINK.findall(export)]
    log_targets = [t.split("#")[0] for t in LINK.findall(log)]
    if not spec_targets:
        problems.append(f"row {story} names no spec file")
    for target in spec_targets:
        if not Path(target).name.startswith(f"spec-{epic}-{number}-"):
            problems.append(f"row {story} names the spec {target} of another story")
    if not log_targets:
        problems.append(f"row {story} names no session log")
    for target in log_targets:
        if f"story-{epic}-{number}-" not in Path(target).name:
            problems.append(
                f"row {story} names the session log {target} of another story"
            )
    linked = {Path(t).name for t in export_targets}
    on_disk = {p.name for p in Path(sessions_dir).glob(f"{epic}-{number}-*.txt")}
    if not export_targets:
        problems.append(f"row {story} names no session export")
    for name in sorted(on_disk - linked):
        problems.append(f"row {story} does not link the export {name}")
    for name in sorted(linked - on_disk):
        problems.append(
            f"row {story} links the export {name}, which is not an export of the story"
        )
    for target in [*spec_targets, *export_targets, *log_targets]:
        if not (Path(base) / target).exists():
            problems.append(f"row {story} names {target}, which does not exist")
    pull = re.search(rf"{re.escape(GITHUB)}/pull/(\d+)\)", pr)
    if not pull:
        problems.append(f"row {story} has no link to its pull request")
    if not re.search(rf"{re.escape(GITHUB)}/commit/[0-9a-f]{{7,40}}\)", merge):
        problems.append(f"row {story} has no link to its merge commit")
    comment = re.search(rf"{re.escape(GITHUB)}/pull/(\d+)#issuecomment-\d+\)", review)
    if not comment:
        problems.append(f"row {story} has no link to its review comment")
    elif pull and comment.group(1) != pull.group(1):
        problems.append(f"row {story} has a review comment of another pull request")
    return problems


def trace_index_problems(text, base, done, sessions_dir):
    """Each table row that starts with a story number is tied to its own story: its spec,
    session log and every export of the story exist and are linked, and it links its pull
    request, merge commit and review comment; and every done story has a row."""
    problems = []
    seen = set()
    for line in text.splitlines():
        match = re.match(r"\| (\d+\.\d+) \|", line)
        if not match:
            continue
        story = match.group(1)
        seen.add(story)
        problems += trace_row_problems(story, table_cells(line), base, sessions_dir)
    for epic, story, _key in done:
        if f"{epic}.{story}" not in seen:
            problems.append(f"story {epic}.{story} has no row")
    return problems


def test_the_trace_index_names_only_files_that_exist_and_covers_every_done_story():
    """DR-5, DR-7, SM-8: every row of `docs/sporbarhet.md` is tied to its own story: it names
    the spec, the session log and every export of the story, and links its pull request,
    merge commit and review comment. The numbers and hashes are not checked against GitHub."""
    assert TRACE_INDEX.exists(), f"{relative(TRACE_INDEX)} does not exist"
    problems = trace_index_problems(
        read(TRACE_INDEX),
        TRACE_INDEX.parent,
        done_stories(read(SPRINT_STATUS)),
        SESSIONS,
    )
    assert not problems, f"{relative(TRACE_INDEX)}: " + "; ".join(problems)


def test_the_readme_links_the_trace_index():
    """DR-5, SM-8: the README links `docs/sporbarhet.md`."""
    assert "(docs/sporbarhet.md" in read(README), (
        f"{relative(README)} does not link the trace index"
    )


def trace_fixture(tmp_path, exports=("1-1-2026.txt",)):
    """A small repository for the trace checks: docs/ as base, the specs, one log, exports."""
    docs = tmp_path / "docs"
    docs.mkdir()
    specs = tmp_path / "_bmad-output"
    specs.mkdir()
    for name in ("spec-1-1-a.md", "spec-1-2-b.md"):
        (specs / name).write_text("x", encoding="utf-8")
    sessions = tmp_path / ".logs/mounia-03/sessions"
    sessions.mkdir(parents=True)
    for name in exports:
        (sessions / name).write_text("x", encoding="utf-8")
    (tmp_path / ".logs/mounia-03/983-story-1-1-a.md").write_text("x", encoding="utf-8")
    return docs, sessions


def trace_row(
    story="1.1",
    spec="spec-1-1-a.md",
    pr=f"[#8](https://{GITHUB}/pull/8)",
    exports=("1-1-2026.txt",),
    log="983-story-1-1-a.md",
):
    export_cell = "<br>".join(f"[e](../.logs/mounia-03/sessions/{e})" for e in exports)
    return (
        f"| {story} | FR-1 | [s](../_bmad-output/{spec}) | {pr} "
        f"| [`abc1234`](https://{GITHUB}/commit/abc1234) "
        f"| [k](https://{GITHUB}/pull/8#issuecomment-1) | [#9](https://{GITHUB}/pull/9) "
        f"| {export_cell} | [l](../.logs/mounia-03/{log}) |"
    )


def test_a_good_trace_row_passes_and_a_row_of_another_story_is_found(tmp_path):
    """DR-5, SM-8: a row is tied to its own story: the spec and the log of another story,
    an unknown export and a row that is missing are each found and named."""
    docs, sessions = trace_fixture(tmp_path)
    assert trace_index_problems(trace_row(), docs, [("1", "1", "k")], sessions) == []
    wrong_spec = trace_row(spec="spec-1-2-b.md")
    assert trace_index_problems(wrong_spec, docs, [], sessions) == [
        "row 1.1 names the spec ../_bmad-output/spec-1-2-b.md of another story"
    ]
    wrong_log = trace_row(log="983-story-1-2-a.md")
    problems = trace_index_problems(wrong_log, docs, [("1", "3", "k")], sessions)
    assert problems == [
        "row 1.1 names the session log ../.logs/mounia-03/983-story-1-2-a.md of another story",
        "row 1.1 names ../.logs/mounia-03/983-story-1-2-a.md, which does not exist",
        "story 1.3 has no row",
    ]


def test_a_trace_row_that_misses_an_export_of_its_story_is_found(tmp_path):
    """DR-5, AG-6: a story with two exports must link both, and no export of another story."""
    docs, sessions = trace_fixture(tmp_path, ("1-1-a.txt", "1-1-b.txt", "1-2-c.txt"))
    one = trace_row(exports=("1-1-a.txt",))
    assert trace_index_problems(one, docs, [], sessions) == [
        "row 1.1 does not link the export 1-1-b.txt"
    ]
    other = trace_row(exports=("1-1-a.txt", "1-1-b.txt", "1-2-c.txt"))
    assert trace_index_problems(other, docs, [], sessions) == [
        "row 1.1 links the export 1-2-c.txt, which is not an export of the story"
    ]
    both = trace_row(exports=("1-1-a.txt", "1-1-b.txt"))
    assert trace_index_problems(both, docs, [], sessions) == []


def test_a_trace_row_without_a_pull_request_link_is_found(tmp_path):
    """DR-7, SM-8: the row needs the links to its pull request, merge commit and review."""
    docs, sessions = trace_fixture(tmp_path)
    no_pr = trace_row(pr="#8")
    assert trace_index_problems(no_pr, docs, [], sessions) == [
        "row 1.1 has no link to its pull request"
    ]
    row = trace_row().replace(
        f"https://{GITHUB}/commit/abc1234", "https://example.org/x"
    )
    assert trace_index_problems(row, docs, [], sessions) == [
        "row 1.1 has no link to its merge commit"
    ]
    row = trace_row().replace("#issuecomment-1", "")
    assert trace_index_problems(row, docs, [], sessions) == [
        "row 1.1 has no link to its review comment"
    ]
    row = trace_row().replace("pull/8#issuecomment", "pull/9#issuecomment")
    assert trace_index_problems(row, docs, [], sessions) == [
        "row 1.1 has a review comment of another pull request"
    ]
    row = trace_row().replace("| FR-1 |", "| FR-1 | extra |")
    assert trace_index_problems(row, docs, [], sessions) == [
        "row 1.1 has 10 cells, not 9"
    ]


# --- no personal data, no local path, no secret (NFR-4) -----------------------------------


# A local path of a person: `/Users/<name>`, `/home/<name>` or `X:\Users\<name>`, where the name
# has three or more characters and does not go on. `/home/runner` is the home of GitHub's
# runners and holds no person. `/Users/<bruker>` (a placeholder) and a bare `/Users/` in prose
# do not match, because `<` and `…` are not name characters.
LOCAL_PATH = re.compile(
    r"(?:/Users/|/home/|[A-Za-z]:\\Users\\)([A-Za-z0-9._-]{3,})(?![A-Za-z0-9._-])"
)
# The home folders of GitHub's runners hold no person: `/home/runner` on Linux and
# `C:\Users\runneradmin` on Windows (the setup test of Story 1.3 names the second).
RUNNER_HOMES = {"/home/": "runner", "\\Users\\": "runneradmin"}
# The domain starts with a letter: `prognose@127.0.0.1` in a database URL and
# `eslint-config-next@16.4.0` in a package version are not addresses.
EMAIL = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z][A-Za-z0-9-]*(?:\.[A-Za-z0-9-]+)+")
KEY_BLOCK = re.compile(r"-----BEGIN [A-Z ]+-----")
# Addresses that hold no personal data:
# - `@users.noreply.github.com`: the GitHub noreply addresses;
# - `git@github.com`: the SSH remote of GitHub, a user name and not a person;
# - `noreply@anthropic.com`: the co-author line of Claude Code on a commit;
# - `@pytest.mark…`, `@pytest.fixture…` and `@pytest.parametrize…`: decorators in a diff.
ALLOWED_ADDRESS = re.compile(
    r"@users\.noreply\.github\.com$|^git@github\.com$|^noreply@anthropic\.com$"
    r"|^\+?@pytest\.(?:mark|fixture|parametrize)(?:\.\w+)*$"
)
SCANNED_SUFFIXES = {".md", ".txt", ".yaml", ".yml", ".json", ".html", ".toml"}
SCANNED_FOLDERS = ("_bmad-output", "docs", ".logs")


def is_runner_home(found):
    """True for `/home/runner` and `X:\\Users\\runneradmin`, the home of a GitHub runner."""
    return any(
        marker in found.group(0) and found.group(1) == name
        for marker, name in RUNNER_HOMES.items()
    )


def privacy_hits(path):
    """(line number, what) for each local path, e-mail address or key block in the file."""
    hits = []
    for number, line in enumerate(read(path).splitlines(), start=1):
        for found in LOCAL_PATH.finditer(line):
            if not is_runner_home(found):
                hits.append((number, "a local path of a person"))
        for found in EMAIL.finditer(line):
            if not ALLOWED_ADDRESS.search(found.group(0)):
                hits.append((number, "an e-mail address"))
        if KEY_BLOCK.search(line):
            hits.append((number, "a key block"))
    return hits


def documents_to_scan(root=REPO_ROOT):
    """The README, `.env.example` and every text file of the scanned folders."""
    root = Path(root)
    files = [root / "README.md", root / ".env.example"]
    for folder in SCANNED_FOLDERS:
        files += [
            path
            for path in (root / folder).rglob("*")
            if path.suffix in SCANNED_SUFFIXES
        ]
    return sorted({path for path in files if path.is_file()})


def test_no_document_holds_personal_data_a_local_path_or_a_secret():
    """NFR-4: the README, `.env.example`, the documents, the logs, the session exports and the
    BMAD output (also its yaml, json, html and toml files) hold no local path of a person, no
    e-mail address other than the allowed ones, and no key block. `/Users/<bruker>` and a
    bare `/Users/` in prose are allowed."""
    files = documents_to_scan()
    assert len(files) > 100, "the documents to scan were not found"
    problems = [
        f"{relative(path)}:{number} holds {what}"
        for path in files
        for number, what in privacy_hits(path)
    ]
    assert not problems, "; ".join(problems)


def hits_of(tmp_path, text):
    file = tmp_path / "f.md"
    file.write_text(text, encoding="utf-8")
    return privacy_hits(file)


def test_each_form_of_a_local_path_is_found_and_the_allowed_forms_pass(tmp_path):
    """NFR-4: `/Users/<name>` with and without a trailing slash, `/home/<name>` and
    `X:\\Users\\<name>` are found; `/Users/<bruker>/x`, a bare `/Users/`, a short name and
    `/home/runner` pass."""
    found = "a local path of a person"
    assert hits_of(tmp_path, "See /Users/anna/prosjekt/x") == [(1, found)]
    assert hits_of(tmp_path, "See /Users/anna") == [(1, found)]
    assert hits_of(tmp_path, "See /home/anna/x") == [(1, found)]
    assert hits_of(tmp_path, "See /home/anna") == [(1, found)]
    assert hits_of(tmp_path, "See C:\\Users\\anna\\x") == [(1, found)]
    assert hits_of(tmp_path, "See /Users/<bruker>/x and a bare /Users/ in prose") == []
    assert hits_of(tmp_path, "See /Users/…") == []
    assert hits_of(tmp_path, "See /Users/ab/x") == []
    assert hits_of(tmp_path, "The runner uses /home/runner/work") == []
    assert hits_of(tmp_path, "In C:\\Users\\runneradmin\\prognose") == []
    assert hits_of(tmp_path, "See /Users/runner/x") == [(1, found)]
    assert hits_of(tmp_path, "See /home/runneradmin/x") == [(1, found)]
    assert hits_of(tmp_path, "See /home/runnerx/work") == [(1, found)]


def test_an_address_and_a_key_are_found_and_the_allowed_addresses_pass(tmp_path):
    """NFR-4: an e-mail address and a key block are found. Allowed: a GitHub noreply address,
    `git@github.com` (the SSH remote of GitHub), `noreply@anthropic.com` (the co-author line
    of Claude Code) and the decorators `@pytest.mark`, `@pytest.fixture` and
    `@pytest.parametrize`; `@pytest.` in another address is found."""
    address = "an e-mail address"
    assert hits_of(tmp_path, "Write to anna@example.com") == [(1, address)]
    assert hits_of(tmp_path, "anna@pytest.example.com") == [(1, address)]
    assert hits_of(tmp_path, "+@pytest.other") == [(1, address)]
    assert hits_of(tmp_path, "-----BEGIN PRIVATE KEY-----") == [(1, "a key block")]
    allowed = (
        "1+x@users.noreply.github.com, git@github.com:IBE160-2026/G40-lyamouri.git, "
        "Co-Authored-By: Claude <noreply@anthropic.com>, +@pytest.mark.parametrize, "
        "+@pytest.fixture"
    )
    assert hits_of(tmp_path, allowed) == []


def test_the_scan_reaches_yaml_json_html_toml_and_env_example(tmp_path):
    """NFR-4: the scan lists the README, `.env.example` and the yaml, json, html, toml, md and
    txt files of `_bmad-output/`, `docs/` and `.logs/`, in subfolders too, and nothing else."""
    names = [
        "README.md",
        ".env.example",
        "_bmad-output/a/b.yaml",
        "_bmad-output/c.yml",
        "_bmad-output/d.json",
        "_bmad-output/e.html",
        "docs/f.toml",
        ".logs/u/s/g.txt",
        ".logs/h.md",
    ]
    skipped = ["src/x.md", "_bmad-output/i.png"]
    for name in [*names, *skipped]:
        path = tmp_path / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text("x", encoding="utf-8")
    assert documents_to_scan(tmp_path) == sorted(tmp_path / name for name in names)


# --- the change logs hold no placeholder (AG-6, DR-5) --------------------------------------

PLANNING = REPO_ROOT / "_bmad-output/planning-artifacts"
CHANGE_LOG_FILES = [
    PRD,
    PLANNING
    / "architecture/architecture-G40-lyamouri-2026-11-17/ARCHITECTURE-SPINE.md",
    PLANNING / "ux-designs/ux-G40-lyamouri-2026-11-15/EXPERIENCE.md",
    PLANNING / "epics.md",
]
PLACEHOLDER = re.compile(r"not committed yet", re.IGNORECASE)


def placeholder_problems(files):
    """The table rows of the files that still say «not committed yet», with file and line."""
    problems = []
    for path in files:
        for number, line in enumerate(read(path).splitlines(), start=1):
            if line.lstrip().startswith("|") and PLACEHOLDER.search(line):
                problems.append(f"{relative(path)}:{number} holds «not committed yet»")
    return problems


def test_no_change_log_row_holds_a_placeholder_for_its_commit():
    """AG-6, DR-5: a row of a change log names its commit; «not committed yet» (any case) in
    a table row of the PRD, the spine, the experience document or `epics.md` is a placeholder
    that was never filled in."""
    for path in CHANGE_LOG_FILES:
        assert path.is_file(), f"{relative(path)} does not exist"
    problems = placeholder_problems(CHANGE_LOG_FILES)
    assert not problems, "; ".join(problems)


def test_a_placeholder_in_a_change_log_row_is_found(tmp_path):
    """AG-6: the check finds the phrase in any case in a table row, names file and line, and
    leaves prose and a filled row alone."""
    file = tmp_path / "log.md"
    file.write_text(
        "| 2026-12-04 | a | b | `686f229` |\n"
        "| 2026-12-04 | a | b | Not Committed Yet (Story 9.9) |\n"
        "Prose says not committed yet.\n"
        "| 2026-12-05 | a | b | not committed yet |\n",
        encoding="utf-8",
    )
    assert placeholder_problems([file]) == [
        f"{file}:2 holds «not committed yet»",
        f"{file}:4 holds «not committed yet»",
    ]


# --- the Krav column follows the story's Requirements line (DR-5, SM-8) -----------------------

EPICS = REPO_ROOT / "_bmad-output/planning-artifacts/epics.md"
FR_ID = re.compile(r"\bFR-\d+[a-z]?\b")


def requirement_lines(epics_text):
    """The `**Requirements:**` line of each `### Story E.S:` section, as {«E.S»: line}."""
    lines = {}
    for section in re.split(r"^### Story ", epics_text, flags=re.MULTILINE)[1:]:
        number = re.match(r"(\d+\.\d+):", section)
        found = re.search(r"\*\*Requirements:\*\* ([^\n]*)", section)
        if number and found:
            lines[number.group(1)] = found.group(1)
    return lines


def krav_problems(index_text, requirements):
    """Every FR id of a story's Requirements line stands in the Krav cell of its row."""
    problems = []
    for line in index_text.splitlines():
        match = re.match(r"\| (\d+\.\d+) \|", line)
        if not match:
            continue
        story = match.group(1)
        if story not in requirements:
            problems.append(f"row {story} has no Requirements line in epics.md")
            continue
        krav = table_cells(line)[1]
        for fr in dict.fromkeys(FR_ID.findall(requirements[story])):
            if not re.search(rf"\b{re.escape(fr)}\b", krav):
                problems.append(f"row {story} lacks {fr} of its Requirements line")
    return problems


def test_every_fr_of_a_stories_requirements_line_is_in_its_trace_row():
    """DR-5, SM-8: the Krav cell of each row of `docs/sporbarhet.md` names every FR (FR-17b
    too) that the `**Requirements:**` line of the story in `epics.md` names."""
    requirements = requirement_lines(read(EPICS))
    assert len(requirements) >= 25, "the Requirements lines of epics.md were not read"
    problems = krav_problems(read(TRACE_INDEX), requirements)
    assert not problems, f"{relative(TRACE_INDEX)}: " + "; ".join(problems)


def test_a_trace_row_that_drops_an_fr_of_its_requirements_line_is_found():
    """DR-5: the check names the row and the FR; FR-17b is not mistaken for FR-17."""
    epics = (
        "### Story 9.1: A\n\n**Priority:** Must. **Requirements:** FR-3, FR-17b; NFR-1.\n\n"
        "### Story 9.2: B\n\n**Priority:** Must. **Requirements:** FR-4.\n"
    )
    requirements = requirement_lines(epics)
    assert requirements == {"9.1": "FR-3, FR-17b; NFR-1.", "9.2": "FR-4."}
    index = "| 9.1 | FR-3, FR-17; NFR-1 | x |\n| 9.2 | FR-4 | x |\n| 9.3 | FR-5 | x |\n"
    assert krav_problems(index, requirements) == [
        "row 9.1 lacks FR-17b of its Requirements line",
        "row 9.3 has no Requirements line in epics.md",
    ]
