"""Regression tests for the professional website and Vite React app templates.

Three tiers so it is useful everywhere:
  1. structural checks: always run, no Node or browser needed
  2. real ``npm install`` + ``vite build``: runs when npm is installed
  3. real Chromium render with console-error and layout checks: runs when
     Playwright's Chromium can launch (skipped, not failed, otherwise)
"""
import functools
import http.server
import json
import re
import shutil
import socketserver
import threading
from html.parser import HTMLParser
from pathlib import Path

import pytest

from app import appbuilder
from app.config import cfg


@pytest.fixture()
def ws(tmp_path, monkeypatch):
    monkeypatch.setattr(cfg, "workspace", tmp_path.resolve())
    return tmp_path


class _Collect(HTMLParser):
    def __init__(self):
        super().__init__()
        self.tags, self.ids, self.hrefs, self.meta = [], set(), [], {}
        self.imgs_without_alt, self.h1 = [], 0

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        self.tags.append(tag)
        if "id" in a:
            self.ids.add(a["id"])
        if tag == "a" and a.get("href"):
            self.hrefs.append(a["href"])
        if tag == "meta" and a.get("name"):
            self.meta[a["name"]] = a.get("content", "")
        if tag == "img" and "alt" not in a:
            self.imgs_without_alt.append(a.get("src"))
        if tag == "h1":
            self.h1 += 1


def _parse(path: Path) -> _Collect:
    c = _Collect()
    c.feed(path.read_text())
    return c


# ------------------------------------------------------------------ tier 1: structure

def test_templates_listed_and_unknown_refused(ws):
    for t in ("vite-react", "static", "website", "vite-react-minimal", "static-minimal"):
        assert t in appbuilder.TEMPLATES
    assert appbuilder.scaffold("x", "cobol").startswith("ERROR")


def test_static_site_is_multipage_with_seo(ws):
    msg = appbuilder.scaffold("site", "static", "Acme Studio", "Design systems for modern teams")
    assert msg.startswith("scaffolded"), msg
    root = ws / "site"
    for f in ("index.html", "about.html", "contact.html", "privacy.html", "404.html",
              "styles.css", "main.js", "favicon.svg", "robots.txt", "sitemap.xml"):
        assert (root / f).is_file(), f
    index = _parse(root / "index.html")
    assert index.h1 == 1, "exactly one h1 per page"
    assert {"features", "pricing", "faq", "main"} <= index.ids
    assert index.meta.get("description") and index.meta.get("viewport")
    assert not index.imgs_without_alt
    text = (root / "index.html").read_text()
    assert "Acme Studio" in text and "Design systems for modern teams" in text
    assert "__TITLE__" not in text and "__TAGLINE__" not in text and "__YEAR__" not in text


def test_static_site_internal_links_resolve(ws):
    appbuilder.scaffold("site", "website", "Acme")
    root = ws / "site"
    for page in root.glob("*.html"):
        for href in _parse(page).hrefs:
            if href.startswith(("http", "mailto:", "#")):
                continue
            target, _, frag = href.partition("#")
            assert (root / target).is_file(), f"{page.name} links to missing {href}"
            if frag:
                assert frag in _parse(root / target).ids, f"{page.name}: #{frag} missing in {target}"


def test_react_app_structure_and_no_placeholders(ws):
    msg = appbuilder.scaffold("app1", "vite-react", "Acme", "Ship faster")
    assert msg.startswith("scaffolded"), msg
    root = ws / "app1"
    pkg = json.loads((root / "package.json").read_text())
    assert pkg["name"] == "app1" and "build" in pkg["scripts"]
    assert {"react", "react-dom"} <= set(pkg["dependencies"])
    comps = {p.stem for p in (root / "src" / "components").glob("*.jsx")}
    assert {"Header", "Hero", "Features", "Pricing", "Faq", "Contact", "Footer", "Testimonials", "Metrics"} <= comps
    for f in root.rglob("*"):
        if f.is_file():
            body = f.read_text()
            assert "__TITLE__" not in body and "__TAGLINE__" not in body and "__YEAR__" not in body, f
    assert "Ship faster" in (root / "src" / "content.js").read_text()
    assert re.search(r"year: 20\d\d", (root / "src" / "content.js").read_text())
    assert "node_modules" in (root / ".gitignore").read_text()


def test_minimal_templates_still_available(ws):
    assert appbuilder.scaffold("m1", "vite-react-minimal", "Mini").startswith("scaffolded")
    assert (ws / "m1" / "src" / "App.jsx").is_file()
    assert not (ws / "m1" / "src" / "components").exists()
    assert appbuilder.scaffold("m2", "static-minimal", "Mini").startswith("scaffolded")
    assert not (ws / "m2" / "about.html").exists()


def test_scaffold_never_overwrites(ws):
    assert appbuilder.scaffold("dup", "static").startswith("scaffolded")
    assert appbuilder.scaffold("dup", "vite-react").startswith("ERROR")


def test_scaffold_tool_exposes_new_templates_and_tagline(ws):
    import app.tools_v2  # noqa: F401  (registers the tool)
    from app import tools
    schema = tools.TOOLS["scaffold_app"]["schema"]["function"]
    props = schema["parameters"]["properties"]
    assert "tagline" in props
    assert {"vite-react", "static", "website"} <= set(props["template"]["enum"])
    # the description is what steers the model: it must mention professional output
    assert "professional" in schema["description"].lower()


def test_agent_tool_path_produces_a_professional_site(ws):
    """Call the tool the way the agent loop does, not the helper directly."""
    import app.tools_v2  # noqa: F401
    from app import tools
    out = tools.run("scaffold_app", {"name": "viatool", "template": "website",
                                     "title": "Via Tool", "tagline": "Calm software"}, {})
    assert "scaffolded" in out, out
    assert "Calm software" in (ws / "viatool" / "index.html").read_text()


def test_design_tokens_guard_known_contrast_bug():
    from app.site_templates.design import BASE_CSS
    # nav CTA must keep white text despite the generic .nav-links a rule
    assert re.search(r"\.nav-links a\.btn-primary[^{]*\{\s*color:\s*#ffffff", BASE_CSS)
    assert "prefers-color-scheme: dark" in BASE_CSS and "prefers-reduced-motion" in BASE_CSS


# ------------------------------------------------------------------ tier 2: real build

@pytest.mark.skipif(shutil.which("npm") is None, reason="npm not installed")
def test_react_app_really_builds(ws):
    appbuilder.scaffold("built", "vite-react", "Acme", "Ship faster")
    out = appbuilder.build("built")
    assert not out.startswith("ERROR"), out[-800:]
    dist = ws / "built" / "dist"
    assert (dist / "index.html").is_file()
    assert list((dist / "assets").glob("*.js")) and list((dist / "assets").glob("*.css"))
    html = (dist / "index.html").read_text()
    assert 'src="./assets/' in html or "src=\"./assets/" in html, "base './' keeps it portable"


# ------------------------------------------------------------------ tier 3: real browser

def _chromium_or_skip():
    sync = pytest.importorskip("playwright.sync_api")
    pw = sync.sync_playwright().start()
    try:
        browser = pw.chromium.launch()
    except Exception as exc:  # missing browser or system libs
        pw.stop()
        pytest.skip(f"chromium unavailable: {str(exc).splitlines()[0][:80]}")
    return pw, browser


def _serve(root: Path):
    handler = functools.partial(http.server.SimpleHTTPRequestHandler, directory=str(root))
    handler.log_message = lambda *a, **k: None
    srv = socketserver.TCPServer(("127.0.0.1", 0), handler)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    return srv, srv.server_address[1]


def _render_checks(browser, url, anchors):
    page = browser.new_page(viewport={"width": 390, "height": 844})
    errors, bad = [], []
    page.on("console", lambda m: errors.append(m.text) if m.type == "error" else None)
    page.on("pageerror", lambda e: errors.append(str(e)))
    page.on("response", lambda r: bad.append(f"{r.status} {r.url}") if r.status >= 400 else None)
    page.goto(url, wait_until="networkidle")
    result = {
        "errors": errors, "bad": bad,
        "h1": page.inner_text("h1"),
        "anchors": {a: page.locator(a).count() > 0 for a in anchors},
        "hscroll": page.evaluate("document.documentElement.scrollWidth > document.documentElement.clientWidth"),
    }
    assert not page.locator("#nav-links").is_visible()
    page.click(".menu-btn")
    result["menu_open"] = page.locator("#nav-links").is_visible()
    result["aria"] = page.get_attribute(".menu-btn", "aria-expanded")
    page.close()
    return result


def test_static_site_renders_in_real_browser(ws):
    pw, browser = _chromium_or_skip()
    srv = None
    try:
        appbuilder.scaffold("rsite", "static", "Acme Studio", "Design systems for modern teams")
        srv, port = _serve(ws / "rsite")
        r = _render_checks(browser, f"http://127.0.0.1:{port}/index.html", ["#features", "#pricing", "#faq"])
        assert r["errors"] == [] and r["bad"] == []
        assert "Design systems for modern teams" in r["h1"]
        assert all(r["anchors"].values()) and not r["hscroll"]
        assert r["menu_open"] and r["aria"] == "true"
        # contact form validation works with real events
        page = browser.new_page()
        page.goto(f"http://127.0.0.1:{port}/contact.html")
        page.click("button[type=submit]")
        assert "valid email" in page.inner_text("#form-note")
        page.fill("input[name=name]", "Sam")
        page.fill("input[name=email]", "sam@example.com")
        page.fill("textarea[name=message]", "Hello there")
        page.click("button[type=submit]")
        assert "Thanks" in page.inner_text("#form-note")
        page.close()
    finally:
        if srv:
            srv.shutdown()
        browser.close()
        pw.stop()


@pytest.mark.skipif(shutil.which("npm") is None, reason="npm not installed")
def test_react_app_renders_in_real_browser(ws):
    pw, browser = _chromium_or_skip()
    srv = None
    try:
        appbuilder.scaffold("rapp", "vite-react", "Acme Studio", "Design systems for modern teams")
        built = appbuilder.build("rapp")
        assert not built.startswith("ERROR"), built[-600:]
        srv, port = _serve(ws / "rapp" / "dist")
        r = _render_checks(browser, f"http://127.0.0.1:{port}/", ["#features", "#pricing", "#faq", "#contact"])
        assert r["errors"] == [] and r["bad"] == []
        assert "Design systems for modern teams" in r["h1"]
        assert all(r["anchors"].values()) and not r["hscroll"]
        assert r["menu_open"] and r["aria"] == "true"
        # React state: FAQ accordion and form validation
        page = browser.new_page()
        page.goto(f"http://127.0.0.1:{port}/")
        page.click("#faq details:nth-of-type(2) summary")
        assert page.locator("#faq details:nth-of-type(2)").get_attribute("open") is not None
        page.click("#contact button[type=submit]")
        assert "valid email" in page.inner_text("#contact .form-note")
        page.close()
    finally:
        if srv:
            srv.shutdown()
        browser.close()
        pw.stop()
