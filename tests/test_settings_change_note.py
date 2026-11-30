"""The settings from before a save, kept for the confirmation (Story 3.2).

FR-21, AD-2, NFR-10. The note holds inputs only, is taken out once, keeps the first
«before» of a double save, and drops what is old or damaged without an error.
"""

from decimal import Decimal

import pytest

from forecasting.settings import ForecastSettings
from web import settings_change as note

PAGE = "/produkter/10012/"
SETTINGS = ForecastSettings(
    method="exponential_smoothing",
    window=5,
    smoothing_factor=Decimal("0.4"),
    unusual_weeks_included=False,
    scenario_percentage=20,
    safety_margin=30,
)


def test_the_settings_come_back_as_they_were_kept():
    """FR-21, AD-2: every setting survives a trip through the session, a Decimal factor
    included."""
    session = {}
    note.remember(session, SETTINGS, PAGE, now=1000)

    assert note.take(session, PAGE, now=1001) == SETTINGS


def test_the_note_holds_the_settings_and_the_time_and_nothing_calculated():
    """AD-2: only inputs are kept, never a result."""
    session = {}
    note.remember(session, SETTINGS, PAGE, now=1000)

    assert set(session) == {note.KEY}
    assert set(session[note.KEY]) == {"at", "path", "settings"}
    assert set(session[note.KEY]["settings"]) == {
        "method",
        "window",
        "smoothing_factor",
        "unusual_weeks_included",
        "scenario_percentage",
        "safety_margin",
    }


def test_the_note_is_taken_out_once():
    """FR-21: a confirmation is shown once, so a second take gives nothing."""
    session = {}
    note.remember(session, SETTINGS, PAGE, now=1000)

    assert note.take(session, PAGE, now=1001) is not None
    assert note.take(session, PAGE, now=1002) is None
    assert note.KEY not in session


def test_a_second_save_keeps_the_first_before():
    """FR-21, NFR-10: two saves in a row confirm the whole change from the first before."""
    session = {}
    note.remember(session, ForecastSettings(), PAGE, now=1000)
    note.remember(session, SETTINGS, PAGE, now=1001)

    assert note.take(session, PAGE, now=1002) == ForecastSettings()


def test_a_save_after_the_limit_replaces_an_old_note():
    """FR-21: a note that nobody took out is not kept for ever."""
    session = {}
    note.remember(session, ForecastSettings(), PAGE, now=1000)
    note.remember(session, SETTINGS, PAGE, now=1000 + note.MAX_AGE_SECONDS + 1)

    assert note.take(session, PAGE, now=1000 + note.MAX_AGE_SECONDS + 2) == SETTINGS


def test_the_limit_is_ten_minutes_and_both_ends_are_checked():
    """FR-21: a note exactly at the limit is read, one second older is dropped, and one from
    the future (a clock that moved) is dropped as well."""
    fresh, old, future = {}, {}, {}
    for session in (fresh, old, future):
        note.remember(session, SETTINGS, PAGE, now=1000)

    assert note.MAX_AGE_SECONDS == 600
    assert note.take(fresh, PAGE, now=1600) == SETTINGS
    assert note.take(old, PAGE, now=1601) is None
    assert note.take(future, PAGE, now=999) is None


@pytest.mark.parametrize(
    "damaged",
    [
        "not a dict",
        None,
        [],
        {},
        {"at": 1000},
        {"at": "1000", "settings": {}},
        {"at": 1000, "settings": "x"},
        {"at": 1000, "settings": {"method": "moving_average"}},
    ],
    ids=repr,
)
def test_a_note_that_cannot_be_read_is_dropped_without_an_error(damaged):
    """FR-21, NFR-10: the page never fails because of an old or damaged note."""
    session = {note.KEY: damaged}

    assert note.take(session, PAGE, now=1001) is None
    assert note.KEY not in session


@pytest.mark.parametrize(
    "field, wrong",
    [
        ("method", "x"),
        ("window", 99),
        ("window", True),
        ("window", "3"),
        ("smoothing_factor", "abc"),
        ("smoothing_factor", "1.5"),
        ("smoothing_factor", "NaN"),
        ("smoothing_factor", None),
        ("unusual_weeks_included", "yes"),
        ("unusual_weeks_included", 1),
        ("scenario_percentage", 51),
        ("safety_margin", -1),
    ],
)
def test_a_value_outside_its_definition_is_dropped(field, wrong):
    """FR-20, FR-21: the core's own check of the settings (a value outside its range raises
    there) is used, so a note cannot give a result a 500."""
    session = {}
    note.remember(session, SETTINGS, PAGE, now=1000)
    session[note.KEY]["settings"][field] = wrong

    assert note.take(session, PAGE, now=1001) is None


def test_a_damaged_note_does_not_stop_a_new_one():
    """FR-21: a note that cannot be read does not keep «remember» from writing a new one."""
    session = {note.KEY: "garbage"}

    note.remember(session, SETTINGS, PAGE, now=1000)

    assert note.take(session, PAGE, now=1001) == SETTINGS


def test_the_note_is_shown_only_on_the_page_it_is_for_and_is_dropped_on_any_other():
    """FR-21: a page other than the one the save returned to shows nothing and takes the
    note out, so «another page: no confirmation» also holds for the overview, and the page
    it was for shows nothing afterwards."""
    session = {}
    note.remember(session, SETTINGS, PAGE, now=1000)

    assert note.take(session, "/produkter/", now=1001) is None
    assert note.KEY not in session
    assert note.take(session, PAGE, now=1002) is None

    note.remember(session, SETTINGS, PAGE, now=1003)
    assert note.take(session, PAGE, now=1004) == SETTINGS


def test_a_second_save_keeps_the_first_before_and_the_newest_page():
    """FR-21, NFR-10: two saves in a row confirm the whole change on the page of the last."""
    session = {}
    note.remember(session, ForecastSettings(), PAGE, now=1000)
    note.remember(session, SETTINGS, "/produkter/", now=1001)

    assert note.take(session, PAGE, now=1002) is None
    note.remember(session, ForecastSettings(), PAGE, now=1000)
    note.remember(session, SETTINGS, "/produkter/", now=1001)
    assert note.take(session, "/produkter/", now=1002) == ForecastSettings()


@pytest.mark.parametrize("path", [None, 5, ["/produkter/"]], ids=repr)
def test_a_note_without_a_usable_path_shows_nothing_and_does_not_fail(path):
    """FR-21, NFR-10: a damaged path is dropped, as every other damage is."""
    session = {}
    note.remember(session, SETTINGS, PAGE, now=1000)
    session[note.KEY]["path"] = path

    assert note.take(session, PAGE, now=1001) is None
    session = {}
    note.remember(session, SETTINGS, PAGE, now=1000)
    del session[note.KEY]["path"]
    assert note.take(session, PAGE, now=1001) is None


def test_a_second_save_renews_the_age_of_the_note():
    """FR-21, NFR-10: the limit counts from the last save, so a double submit near the limit
    is not confirmed as nothing: the first before is read 700 s after it was kept, 200 s
    after the second save."""
    session = {}
    note.remember(session, ForecastSettings(), PAGE, now=1000)
    note.remember(session, SETTINGS, PAGE, now=1500)

    assert note.take(session, PAGE, now=1700) == ForecastSettings()
