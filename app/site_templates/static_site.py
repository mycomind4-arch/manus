"""Static, dependency-free multi-page marketing website (no build step)."""

from .design import BASE_CSS, FAVICON_SVG

_HEAD = """<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <title>%(page_title)s</title>
  <meta name="description" content="%(desc)s" />
  <meta name="theme-color" content="#4f46e5" />
  <meta property="og:type" content="website" />
  <meta property="og:title" content="%(page_title)s" />
  <meta property="og:description" content="%(desc)s" />
  <meta name="twitter:card" content="summary" />
  <link rel="icon" href="favicon.svg" type="image/svg+xml" />
  <link rel="canonical" href="%(canon)s" />
  <link rel="stylesheet" href="styles.css" />
</head>
<body>
  <a class="skip" href="#main">Skip to content</a>
  <header class="site-header">
    <div class="container nav">
      <a class="brand" href="index.html"><img src="favicon.svg" alt="" width="30" height="30" />__TITLE__</a>
      <button class="menu-btn" aria-label="Toggle menu" aria-expanded="false" aria-controls="nav-links">&#9776;</button>
      <ul class="nav-links" id="nav-links">
        <li><a href="index.html#features">Features</a></li>
        <li><a href="index.html#pricing">Pricing</a></li>
        <li><a href="about.html">About</a></li>
        <li><a href="contact.html">Contact</a></li>
        <li><a class="btn btn-primary" href="contact.html">Get started</a></li>
      </ul>
    </div>
  </header>
  <main id="main">
"""

_FOOT = """  </main>
  <footer class="site-footer">
    <div class="container foot">
      <div>&copy; __YEAR__ __TITLE__. All rights reserved.</div>
      <ul>
        <li><a href="index.html">Home</a></li>
        <li><a href="about.html">About</a></li>
        <li><a href="contact.html">Contact</a></li>
        <li><a href="privacy.html">Privacy</a></li>
      </ul>
    </div>
  </footer>
  <script src="main.js"></script>
</body>
</html>
"""


def _page(title: str, desc: str, canon: str, body: str) -> str:
    return (_HEAD % {"page_title": title, "desc": desc, "canon": canon}) + body + _FOOT


_INDEX_BODY = """    <section class="hero">
      <div class="container hero-grid">
        <div>
          <span class="eyebrow">__TITLE__</span>
          <h1>__TAGLINE__ <span class="grad">without the busywork.</span></h1>
          <p class="lead">A fast, reliable platform that helps your team ship better work in less time. Set up in minutes, scale when you are ready.</p>
          <div class="btn-row">
            <a class="btn btn-primary" href="contact.html">Start free</a>
            <a class="btn btn-ghost" href="#features">See how it works</a>
          </div>
          <div class="badges"><span>No credit card</span><span>Cancel anytime</span><span>Setup in 5 minutes</span></div>
        </div>
        <div class="panel" role="img" aria-label="Product dashboard preview">
          <div class="dots"><i></i><i></i><i></i></div>
          <div class="stat-row">
            <div class="stat"><b>12.4k</b><small>Visitors</small></div>
            <div class="stat"><b>38%</b><small>Conversion</small></div>
            <div class="stat"><b>$84k</b><small>Revenue</small></div>
          </div>
          <div class="bars"><i style="height:35%"></i><i style="height:55%"></i><i style="height:45%"></i><i style="height:70%"></i><i style="height:62%"></i><i style="height:88%"></i><i style="height:100%"></i></div>
        </div>
      </div>
    </section>

    <section class="section soft" aria-label="Key numbers">
      <div class="container metrics">
        <div><b>10k+</b><span>Active customers</span></div>
        <div><b>99.9%</b><span>Uptime</span></div>
        <div><b>4.9/5</b><span>Average rating</span></div>
        <div><b>24/7</b><span>Support</span></div>
      </div>
    </section>

    <section class="section" id="features">
      <div class="container">
        <div class="section-head">
          <span class="eyebrow">Features</span>
          <h2>Everything you need, nothing you do not</h2>
          <p class="lead">Thoughtful tools that stay out of your way and make the important work obvious.</p>
        </div>
        <div class="grid cols-3">
          <article class="card"><div class="icon" aria-hidden="true">&#9889;</div><h3>Fast by default</h3><p>Optimised pages that load instantly on any device and any connection.</p></article>
          <article class="card"><div class="icon" aria-hidden="true">&#128274;</div><h3>Secure and private</h3><p>Your data stays yours, with sensible defaults and clear controls.</p></article>
          <article class="card"><div class="icon" aria-hidden="true">&#128202;</div><h3>Clear insights</h3><p>See what is working at a glance and act on it the same day.</p></article>
          <article class="card"><div class="icon" aria-hidden="true">&#129309;</div><h3>Built for teams</h3><p>Share, review and approve together without the back and forth.</p></article>
          <article class="card"><div class="icon" aria-hidden="true">&#128268;</div><h3>Works with your tools</h3><p>Connect the apps you already use in a few clicks.</p></article>
          <article class="card"><div class="icon" aria-hidden="true">&#128172;</div><h3>Real human support</h3><p>Talk to a person who knows the product, any time you need.</p></article>
        </div>
      </div>
    </section>

    <section class="section soft" id="testimonials">
      <div class="container">
        <div class="section-head"><span class="eyebrow">Loved by teams</span><h2>What customers say</h2></div>
        <div class="grid cols-3">
          <figure class="card quote" style="margin:0"><p>&ldquo;We launched in a week and saw results in the first month. It simply works.&rdquo;</p><div class="who"><div class="avatar">AR</div><div><b>Alex Rivera</b><small>Founder, Northwind</small></div></div></figure>
          <figure class="card quote" style="margin:0"><p>&ldquo;The cleanest tool our team has adopted. Onboarding took an afternoon.&rdquo;</p><div class="who"><div class="avatar">PS</div><div><b>Priya Shah</b><small>Operations Lead, Lumen</small></div></div></figure>
          <figure class="card quote" style="margin:0"><p>&ldquo;Support answered in minutes and fixed it on the spot. Rare and appreciated.&rdquo;</p><div class="who"><div class="avatar">JK</div><div><b>Jordan Kim</b><small>Director, Fieldwork</small></div></div></figure>
        </div>
      </div>
    </section>

    <section class="section" id="pricing">
      <div class="container">
        <div class="section-head"><span class="eyebrow">Pricing</span><h2>Simple, honest pricing</h2><p class="lead">Start free. Upgrade when it is paying for itself.</p></div>
        <div class="grid cols-3">
          <div class="card price"><h3>Starter</h3><div class="amount">$0<small> /month</small></div><p>For trying things out.</p><ul><li>1 project</li><li>Community support</li><li>Basic analytics</li></ul><a class="btn btn-ghost" href="contact.html">Get started</a></div>
          <div class="card price featured"><span class="tag">MOST POPULAR</span><h3>Pro</h3><div class="amount">$29<small> /month</small></div><p>For growing teams.</p><ul><li>Unlimited projects</li><li>Priority support</li><li>Advanced analytics</li><li>Team workspaces</li></ul><a class="btn btn-primary" href="contact.html">Start free trial</a></div>
          <div class="card price"><h3>Business</h3><div class="amount">$99<small> /month</small></div><p>For larger organisations.</p><ul><li>Everything in Pro</li><li>SSO and audit log</li><li>Dedicated manager</li></ul><a class="btn btn-ghost" href="contact.html">Contact sales</a></div>
        </div>
      </div>
    </section>

    <section class="section soft" id="faq">
      <div class="container" style="max-width:780px">
        <div class="section-head"><span class="eyebrow">FAQ</span><h2>Common questions</h2></div>
        <details open><summary>How long does setup take?</summary><p>Most teams are live within an afternoon. There is nothing to install.</p></details>
        <details><summary>Can I cancel at any time?</summary><p>Yes. There are no contracts and no cancellation fees.</p></details>
        <details><summary>Do you offer refunds?</summary><p>If it is not right for you in the first 30 days, we will refund you in full.</p></details>
      </div>
    </section>

    <section class="section">
      <div class="container"><div class="cta">
        <h2>Ready to get started?</h2>
        <p class="lead">Join thousands of teams already doing their best work with __TITLE__.</p>
        <div class="btn-row" style="justify-content:center"><a class="btn btn-primary" href="contact.html">Start free today</a></div>
      </div></div>
    </section>
"""

_ABOUT_BODY = """    <section class="section">
      <div class="container" style="max-width:820px">
        <span class="eyebrow">About</span>
        <h1>We build tools people actually enjoy using</h1>
        <p class="lead">__TITLE__ started with a simple belief: good software should save you time, not take it.</p>
        <h2 style="margin-top:1.6em">Our story</h2>
        <p>We were frustrated by bloated products and slow support, so we set out to build something calmer and more useful. Today thousands of teams rely on us every day.</p>
        <h2>What we value</h2>
        <div class="grid cols-3">
          <div class="card"><h3>Clarity</h3><p>Simple beats clever, every time.</p></div>
          <div class="card"><h3>Care</h3><p>We sweat the details so you do not have to.</p></div>
          <div class="card"><h3>Honesty</h3><p>Plain pricing and straight answers.</p></div>
        </div>
      </div>
    </section>
"""

_CONTACT_BODY = """    <section class="section">
      <div class="container center" style="max-width:680px">
        <span class="eyebrow">Contact</span>
        <h1>Let us talk</h1>
        <p class="lead">Tell us a little about what you need and we will reply within one business day.</p>
        <form class="form" id="contact-form" novalidate>
          <label>Name<input name="name" autocomplete="name" required /></label>
          <label>Email<input name="email" type="email" autocomplete="email" required /></label>
          <label>Message<textarea name="message" required></textarea></label>
          <button class="btn btn-primary" type="submit">Send message</button>
          <p class="form-note" id="form-note" role="status" aria-live="polite"></p>
        </form>
      </div>
    </section>
"""

_PRIVACY_BODY = """    <section class="section">
      <div class="container" style="max-width:780px">
        <h1>Privacy policy</h1>
        <p class="lead">Last updated __YEAR__.</p>
        <p>This is a template policy. Replace it with text that reflects how your business collects and uses data before you launch.</p>
        <h2>What we collect</h2><p>Only the information you choose to give us, such as your name and email when you contact us.</p>
        <h2>How we use it</h2><p>To reply to you and to improve the service. We do not sell personal data.</p>
      </div>
    </section>
"""

_NOT_FOUND_BODY = """    <section class="section center"><div class="container">
      <span class="eyebrow">404</span><h1>Page not found</h1>
      <p class="lead">The page you are looking for has moved or never existed.</p>
      <div class="btn-row" style="justify-content:center"><a class="btn btn-primary" href="index.html">Back to home</a></div>
    </div></section>
"""

MAIN_JS = """// Mobile menu, validated contact form, and a footer year. No dependencies.
(function () {
  var btn = document.querySelector('.menu-btn');
  var links = document.getElementById('nav-links');
  if (btn && links) {
    btn.addEventListener('click', function () {
      var open = links.classList.toggle('open');
      btn.setAttribute('aria-expanded', String(open));
    });
  }
  var form = document.getElementById('contact-form');
  if (form) {
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      var note = document.getElementById('form-note');
      var data = new FormData(form);
      var email = String(data.get('email') || '');
      if (!data.get('name') || !/^[^@\\s]+@[^@\\s]+\\.[^@\\s]+$/.test(email) || !data.get('message')) {
        note.style.color = '#dc2626';
        note.textContent = 'Please fill in your name, a valid email and a message.';
        return;
      }
      note.style.color = '';
      note.textContent = 'Thanks! Your message is ready to send. Connect a form backend to deliver it.';
      form.reset();
    });
  }
})();
"""

_SITEMAP = """<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
  <url><loc>/index.html</loc></url>
  <url><loc>/about.html</loc></url>
  <url><loc>/contact.html</loc></url>
  <url><loc>/privacy.html</loc></url>
</urlset>
"""

STATIC_SITE_FILES = {
    "index.html": _page("__TITLE__ | __TAGLINE__", "__TAGLINE__. __TITLE__ helps your team ship better work in less time.",
                        "index.html", _INDEX_BODY),
    "about.html": _page("About | __TITLE__", "Learn about __TITLE__, our story and our values.", "about.html", _ABOUT_BODY),
    "contact.html": _page("Contact | __TITLE__", "Get in touch with the __TITLE__ team.", "contact.html", _CONTACT_BODY),
    "privacy.html": _page("Privacy | __TITLE__", "How __TITLE__ handles your data.", "privacy.html", _PRIVACY_BODY),
    "404.html": _page("Not found | __TITLE__", "Page not found.", "404.html", _NOT_FOUND_BODY),
    "styles.css": BASE_CSS,
    "main.js": MAIN_JS,
    "favicon.svg": FAVICON_SVG,
    "robots.txt": "User-agent: *\nAllow: /\nSitemap: /sitemap.xml\n",
    "sitemap.xml": _SITEMAP,
}
