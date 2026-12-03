"""The wording of the unusual-weeks switch below the chart (AD-4; FR-21, UX-DR25).

The state is said in bold, then what switching does, then the scope of the change. The
included state is the Message Catalogue's; the catalogue says the excluded state mirrors it,
so this story wrote its two sentences with the words of Innstillinger and of the
confirmation, and added them to EXPERIENCE.md. Only the standard library and `explanation/`
are imported (AD-1).
"""

from typing import NamedTuple

from explanation import settings_bar
from explanation import settings_form as form


class SwitchTexts(NamedTuple):
    """What the switch says in one state, and the label of the button used without a script."""

    state: str
    action: str
    scope: str
    save: str
    name: str


# The accessible name of the switch (NFR-11, WCAG 2.2 SC 4.1.2 and 2.5.3): the same in both
# states and contained in the visible text, so it cannot contradict the checked state. The
# action and the scope describe the switch. The state sentence is only shown: it begins with
# the name, so as a description it made VoiceOver say «Uvanlige uker» twice.
NAME = form.UNUSUAL_LABEL
STATE_INCLUDED = f"{form.UNUSUAL_LABEL} tas med."
ACTION_INCLUDED = "Slå av for å holde dem utenfor."
STATE_EXCLUDED = f"{form.UNUSUAL_LABEL} holdes utenfor."
ACTION_EXCLUDED = "Slå på for å ta dem med."


def switch_texts(included):
    """The texts of the switch for the company's setting: «Uvanlige uker tas med.» when the
    unusual weeks are included, and its mirror when they are left out."""
    if included:
        state, action = STATE_INCLUDED, ACTION_INCLUDED
    else:
        state, action = STATE_EXCLUDED, ACTION_EXCLUDED
    return SwitchTexts(state, action, settings_bar.SCOPE_NOTE, form.SAVE, NAME)
