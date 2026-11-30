"""The text of a page without the parts that change from one run to the next.

A page holds a masked CSRF token (64 random letters and digits) and, in the address of each
script and stylesheet, the modification time of the file (`?v=1764340250`). A test that looks
for a short text or number in a whole page can find it there by chance, so such a test reads
the page through `without_random_text` (code review of Story 3.1, the CI run of PR #65).
"""

import re

CSRF_TOKEN = re.compile(r'name="csrfmiddlewaretoken" value="[^"]+"')
ASSET_VERSION = re.compile(r"\?v=\d+")


def without_random_text(html):
    """The page without its CSRF tokens and the versions of its asset addresses."""
    return ASSET_VERSION.sub("", CSRF_TOKEN.sub("", html))
