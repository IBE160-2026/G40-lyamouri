"""The search of the product list (FR-2, UX-DR19; AD-2).

The search only chooses which of the company's own products the list shows, after the
products are grouped and ordered. It never reads the database, and it never changes a
calculated value. `app.js` filters the same way while typing.
"""

# A longer text cannot be a product number or a name, and the field is not a place to store it.
MAX_LENGTH = 100


def search_text(raw):
    """The text of a search from the query string: trimmed, and empty when none."""
    return (raw or "").strip()[:MAX_LENGTH]


def matches(search, product_number, name):
    """Whether the product number or the name contains the search text, without regard
    to case. An empty search matches every product."""
    if not search:
        return True
    needle = search.casefold()
    return needle in product_number.casefold() or needle in name.casefold()
