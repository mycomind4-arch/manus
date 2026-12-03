"""Professional project templates used by the app builder.

Each template is a plain dict of ``relative path -> file contents`` with a few
placeholders substituted at scaffold time:

    __TITLE__    brand / site name
    __SLUG__     url-safe project name
    __TAGLINE__  one-line value proposition
    __YEAR__     current year

Keeping the files as data (not code) means the agent can read, diff and extend
them, and the tests can render and browser-check every template.
"""

from .design import BASE_CSS, FAVICON_SVG  # noqa: F401
from .react_site import REACT_PACKAGE, REACT_SITE_FILES  # noqa: F401
from .static_site import STATIC_SITE_FILES  # noqa: F401
