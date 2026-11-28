"""The template filters for domain numbers (AD-3), the chart's coordinate and the asset tag.

The number filters only call `forecasting/display.py`, so a template never rounds or
formats a number itself.
"""

import os

from django import template
from django.contrib.staticfiles import finders
from django.templatetags.static import static

from forecasting import display
from web import chart

register = template.Library()

register.filter("one_decimal", display.one_decimal)
register.filter("two_decimals", display.two_decimals)
register.filter("whole_number", display.whole_number)
register.filter("percent", display.percent)
register.filter("weeks_of_cover", display.weeks_of_cover)
register.filter("suggested_quantity", display.suggested_quantity)

# A position in the chart is written with a decimal point for the SVG, not as a domain number.
register.filter("coord", chart.coordinate)


@register.simple_tag
def asset(path):
    """The URL of a static file with the file's modification time as its version, such as
    «/static/web/app.js?v=1764340250» (AD-11).

    The static files carry only `Last-Modified`, no `Cache-Control` or `ETag`, so a browser
    keeps a copy for a tenth of the file's age without asking. Safari kept an older `app.js`
    that way after the file changed, while the stylesheet, changed more recently, was
    fetched again. A new URL for every change of the file makes the browser ask.
    """
    url = static(path)
    found = finders.find(path)
    return f"{url}?v={int(os.stat(found).st_mtime)}" if found else url
