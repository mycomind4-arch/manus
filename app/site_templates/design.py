"""Shared design tokens and base stylesheet: one visual language for every template."""

FAVICON_SVG = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64">
  <defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0" stop-color="#6366f1"/><stop offset="1" stop-color="#06b6d4"/>
  </linearGradient></defs>
  <rect width="64" height="64" rx="14" fill="url(#g)"/>
  <path d="M20 44V20h10c7 0 11 3.6 11 9s-4 9-11 9h-4v6z M26 33h4c3 0 5-1.5 5-4s-2-4-5-4h-4z" fill="#fff"/>
</svg>
"""

# Mobile-first, no external fonts or CDNs: it renders identically offline.
BASE_CSS = """/* Design tokens */
:root {
  --bg: #ffffff;
  --bg-soft: #f6f7fb;
  --surface: #ffffff;
  --text: #0f172a;
  --muted: #4a5468;
  --line: #e4e7ef;
  --brand: #4f46e5;
  --brand-2: #06b6d4;
  --brand-ink: #ffffff;
  --radius: 14px;
  --shadow: 0 1px 2px rgba(15,23,42,.06), 0 8px 24px rgba(15,23,42,.06);
  --max: 1120px;
  --font: ui-sans-serif, system-ui, -apple-system, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif;
}
@media (prefers-color-scheme: dark) {
  :root {
    --bg: #0b1020; --bg-soft: #0f1630; --surface: #121a35; --text: #eef1fb;
    --muted: #aab4d0; --line: #222c4d; --brand: #8b93ff; --brand-ink: #0b1020; --shadow: 0 1px 2px rgba(0,0,0,.4), 0 8px 24px rgba(0,0,0,.35);
  }
}

*, *::before, *::after { box-sizing: border-box; }
html { scroll-behavior: smooth; -webkit-text-size-adjust: 100%; }
body { margin: 0; font-family: var(--font); font-size: 17px; line-height: 1.65;
       color: var(--text); background: var(--bg); -webkit-font-smoothing: antialiased; }
img, svg { max-width: 100%; display: block; }
a { color: var(--brand); text-decoration: none; }
a:hover { text-decoration: underline; }
h1, h2, h3 { line-height: 1.15; letter-spacing: -0.02em; margin: 0 0 .5em; }
h1 { font-size: clamp(2.4rem, 5.5vw, 4rem); }
h2 { font-size: clamp(1.7rem, 3.2vw, 2.4rem); }
h3 { font-size: 1.2rem; }
p { margin: 0 0 1em; }
:focus-visible { outline: 3px solid var(--brand-2); outline-offset: 3px; border-radius: 6px; }

.container { width: min(100% - 40px, var(--max)); margin-inline: auto; }
.section { padding: clamp(56px, 8vw, 104px) 0; }
.section.soft { background: var(--bg-soft); }
.eyebrow { display: inline-block; font-size: .8rem; font-weight: 700; letter-spacing: .12em;
           text-transform: uppercase; color: var(--brand); margin-bottom: 12px; }
.lead { font-size: 1.2rem; color: var(--muted); max-width: 60ch; }
.center { text-align: center; } .center .lead { margin-inline: auto; }

.skip { position: absolute; left: -999px; top: 8px; background: #4f46e5; color: #fff;
        padding: 8px 14px; border-radius: 8px; z-index: 100; }
.skip:focus { left: 8px; }

/* Header */
.site-header { position: sticky; top: 0; z-index: 50; backdrop-filter: saturate(180%) blur(12px);
               background: color-mix(in srgb, var(--bg) 82%, transparent); border-bottom: 1px solid var(--line); }
.nav { display: flex; align-items: center; justify-content: space-between; height: 68px; gap: 16px; }
.brand { display: flex; align-items: center; gap: 10px; font-weight: 800; color: var(--text); font-size: 1.1rem; }
.brand:hover { text-decoration: none; }
.brand img { width: 30px; height: 30px; }
.nav-links { display: flex; align-items: center; gap: 26px; list-style: none; margin: 0; padding: 0; }
.nav-links a { color: var(--muted); font-weight: 500; font-size: .98rem; }
.nav-links a:hover { color: var(--text); text-decoration: none; }
.nav-links a.btn-primary, .nav-links a.btn-primary:hover { color: #ffffff; }
.menu-btn { display: none; background: none; border: 1px solid var(--line); border-radius: 10px;
            width: 44px; height: 44px; color: var(--text); cursor: pointer; font-size: 1.2rem; }
@media (max-width: 800px) {
  .menu-btn { display: inline-grid; place-items: center; }
  .nav-links { position: absolute; left: 0; right: 0; top: 68px; flex-direction: column; align-items: stretch;
               gap: 0; background: var(--bg); border-bottom: 1px solid var(--line); display: none; padding: 8px 20px 16px; }
  .nav-links.open { display: flex; }
  .nav-links a { display: block; padding: 12px 4px; }
}

/* Buttons */
.btn { display: inline-flex; align-items: center; justify-content: center; gap: 8px; font: inherit; font-weight: 600;
       padding: 13px 22px; border-radius: 12px; border: 1px solid transparent; cursor: pointer;
       transition: transform .15s ease, box-shadow .15s ease, background .15s ease; }
.btn:hover { text-decoration: none; transform: translateY(-1px); }
.btn-primary { background: linear-gradient(135deg, #4f46e5, #7c3aed); color: #ffffff;
               box-shadow: 0 8px 20px rgba(79,70,229,.35); }
.btn-ghost { background: transparent; color: var(--text); border-color: var(--line); }
.btn-ghost:hover { background: var(--bg-soft); }
.btn-row { display: flex; flex-wrap: wrap; gap: 12px; margin-top: 28px; }

/* Hero */
.hero { position: relative; overflow: hidden; padding: clamp(64px, 10vw, 128px) 0 clamp(56px, 8vw, 96px); }
.hero::before { content: ""; position: absolute; inset: -20% -10% auto -10%; height: 70%; z-index: -1;
  background: radial-gradient(60% 60% at 30% 30%, rgba(99,102,241,.28), transparent 70%),
              radial-gradient(50% 50% at 80% 20%, rgba(6,182,212,.22), transparent 70%); }
.hero h1 .grad { background: linear-gradient(135deg, var(--brand), var(--brand-2)); -webkit-background-clip: text;
                 background-clip: text; color: transparent; }
.hero-grid { display: grid; gap: 48px; grid-template-columns: 1.1fr .9fr; align-items: center; }
@media (max-width: 900px) { .hero-grid { grid-template-columns: 1fr; } }
.badges { display: flex; flex-wrap: wrap; gap: 8px 18px; margin-top: 28px; color: var(--muted); font-size: .92rem; }
.badges span::before { content: "\\2713\\00a0"; color: var(--brand-2); font-weight: 800; }

/* Mock product panel in the hero */
.panel { background: var(--surface); border: 1px solid var(--line); border-radius: 18px; box-shadow: var(--shadow); padding: 18px; }
.panel .dots { display: flex; gap: 6px; margin-bottom: 14px; }
.panel .dots i { width: 10px; height: 10px; border-radius: 50%; background: var(--line); display: block; }
.stat-row { display: grid; grid-template-columns: repeat(3, 1fr); gap: 10px; margin-bottom: 14px; }
.stat { background: var(--bg-soft); border-radius: 12px; padding: 12px; }
.stat b { display: block; font-size: 1.35rem; letter-spacing: -.02em; }
.stat small { color: var(--muted); }
.bars { display: flex; align-items: flex-end; gap: 8px; height: 120px; }
.bars i { flex: 1; border-radius: 8px 8px 3px 3px; background: linear-gradient(180deg, var(--brand), var(--brand-2)); opacity: .9; }

/* Cards and grids */
.grid { display: grid; gap: 22px; }
.grid.cols-3 { grid-template-columns: repeat(3, 1fr); }
.grid.cols-2 { grid-template-columns: repeat(2, 1fr); }
@media (max-width: 900px) { .grid.cols-3 { grid-template-columns: repeat(2, 1fr); } }
@media (max-width: 640px) { .grid.cols-3, .grid.cols-2 { grid-template-columns: 1fr; } }
.card { background: var(--surface); border: 1px solid var(--line); border-radius: var(--radius); padding: 26px; box-shadow: var(--shadow); }
.card p { color: var(--muted); margin: 0; }
.icon { width: 46px; height: 46px; border-radius: 12px; display: grid; place-items: center; margin-bottom: 16px;
        background: linear-gradient(135deg, rgba(79,70,229,.14), rgba(6,182,212,.18)); color: var(--brand); font-size: 1.4rem; }
.section-head { max-width: 680px; margin: 0 auto 48px; text-align: center; }
.section-head .lead { margin-inline: auto; }

/* Logos / metrics */
.metrics { display: grid; grid-template-columns: repeat(4, 1fr); gap: 20px; text-align: center; }
@media (max-width: 720px) { .metrics { grid-template-columns: repeat(2, 1fr); } }
.metrics b { display: block; font-size: clamp(1.8rem, 4vw, 2.6rem); letter-spacing: -.03em; }
.metrics span { color: var(--muted); font-size: .95rem; }

/* Pricing */
.price { display: flex; flex-direction: column; }
.price.featured { border-color: var(--brand); box-shadow: 0 0 0 2px var(--brand), var(--shadow); position: relative; }
.price .tag { position: absolute; top: -13px; left: 24px; background: #4f46e5; color: #fff; font-size: .75rem;
              font-weight: 700; padding: 4px 12px; border-radius: 999px; letter-spacing: .04em; }
.price .amount { font-size: 2.6rem; font-weight: 800; letter-spacing: -.03em; margin: 8px 0; }
.price .amount small { font-size: 1rem; color: var(--muted); font-weight: 500; }
.price ul { list-style: none; padding: 0; margin: 18px 0 24px; flex: 1; }
.price li { padding: 7px 0; color: var(--muted); }
.price li::before { content: "\\2713\\00a0\\00a0"; color: var(--brand-2); font-weight: 800; }

/* Testimonials */
.quote p { color: var(--text); font-size: 1.05rem; }
.who { display: flex; align-items: center; gap: 12px; margin-top: 18px; }
.avatar { width: 42px; height: 42px; border-radius: 50%; display: grid; place-items: center; color: #fff; font-weight: 700;
          background: linear-gradient(135deg, var(--brand), var(--brand-2)); }
.who small { display: block; color: var(--muted); }

/* FAQ */
details { background: var(--surface); border: 1px solid var(--line); border-radius: var(--radius); padding: 18px 22px; margin-bottom: 12px; }
summary { cursor: pointer; font-weight: 600; list-style-position: outside; }
details p { margin: 12px 0 0; color: var(--muted); }

/* CTA band + forms */
.cta { background: linear-gradient(135deg, #312e81, #0e7490); color: #fff; border-radius: 24px; padding: clamp(32px, 6vw, 64px); text-align: center; }
.cta .lead { color: rgba(255,255,255,.82); margin-inline: auto; }
.cta .btn-primary { background: #fff; color: #312e81; box-shadow: none; }
.cta h2 { color: #fff; }
.form { display: grid; gap: 14px; max-width: 520px; margin: 0 auto; text-align: left; }
label { font-weight: 600; font-size: .92rem; display: grid; gap: 6px; }
input, textarea { font: inherit; color: var(--text); background: var(--surface); border: 1px solid var(--line);
                  border-radius: 10px; padding: 12px 14px; width: 100%; }
textarea { min-height: 120px; resize: vertical; }
.form-note { min-height: 1.4em; font-size: .92rem; color: var(--brand-2); margin: 0; }

/* Footer */
.site-footer { border-top: 1px solid var(--line); padding: 40px 0; color: var(--muted); font-size: .94rem; }
.foot { display: flex; flex-wrap: wrap; gap: 16px 32px; justify-content: space-between; align-items: center; }
.foot ul { list-style: none; display: flex; flex-wrap: wrap; gap: 8px 22px; margin: 0; padding: 0; }
.foot a { color: var(--muted); }

@media (prefers-reduced-motion: reduce) { html { scroll-behavior: auto; } .btn { transition: none; } }
"""
