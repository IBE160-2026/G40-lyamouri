"""The search of the product list (FR-2, UX-DR19; AD-2).

The search only chooses which of the company's own products the list shows, after the
products are grouped and ordered. It never reads the database, and it never changes a
calculated value. `app.js` filters while typing by the same idea, not by the same code: it
lowercases with `toLowerCase` where this module uses `casefold`, so a letter such as ß is
compared differently, it reads a product number from its address, and it does not cut the
text (the field's `maxlength` does). Neither side normalises Unicode. The model allows any
5 characters in a product number (the seed holds digits only), and no product name in the
seed holds a letter that `toLowerCase` and `casefold` treat differently, so the lists agree
on the data of this application; the server decides on Enter.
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
