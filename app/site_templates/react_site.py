"""Professional Vite + React landing-page app, split into real components."""


from .design import BASE_CSS, FAVICON_SVG

REACT_PACKAGE = {
    "name": "app",
    "private": True,
    "version": "0.1.0",
    "type": "module",
    "scripts": {"dev": "vite", "build": "vite build", "preview": "vite preview --host 0.0.0.0"},
    "dependencies": {"react": "^18.3.1", "react-dom": "^18.3.1"},
    "devDependencies": {"vite": "^5.4.0", "@vitejs/plugin-react": "^4.3.1"},
}

_INDEX = """<!doctype html>
<html lang="en">
  <head>
    <meta charset="utf-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1" />
    <title>__TITLE__ | __TAGLINE__</title>
    <meta name="description" content="__TAGLINE__. __TITLE__ helps your team ship better work in less time." />
    <meta name="theme-color" content="#4f46e5" />
    <meta property="og:type" content="website" />
    <meta property="og:title" content="__TITLE__" />
    <meta property="og:description" content="__TAGLINE__" />
    <link rel="icon" href="/favicon.svg" type="image/svg+xml" />
  </head>
  <body>
    <div id="root"></div>
    <noscript>__TITLE__ needs JavaScript to run.</noscript>
    <script type="module" src="/src/main.jsx"></script>
  </body>
</html>
"""

_VITE_CONFIG = """import { defineConfig } from 'vite'
import react from '@vitejs/plugin-react'

// base './' keeps the production build working from any sub-path (previews, GitHub Pages).
export default defineConfig({
  base: './',
  plugins: [react()],
  server: { host: '0.0.0.0', port: Number(process.env.PORT) || 5173 },
})
"""

_MAIN = """import React from 'react'
import { createRoot } from 'react-dom/client'
import App from './App.jsx'
import './styles.css'

createRoot(document.getElementById('root')).render(
  <React.StrictMode>
    <App />
  </React.StrictMode>,
)
"""

_CONTENT = """// All copy lives here. Edit this file to rebrand the whole site.
export const site = {
  name: '__TITLE__',
  tagline: '__TAGLINE__',
  year: __YEAR__,
}

export const nav = [
  { label: 'Features', href: '#features' },
  { label: 'Pricing', href: '#pricing' },
  { label: 'FAQ', href: '#faq' },
  { label: 'Contact', href: '#contact' },
]

export const metrics = [
  { value: '10k+', label: 'Active customers' },
  { value: '99.9%', label: 'Uptime' },
  { value: '4.9/5', label: 'Average rating' },
  { value: '24/7', label: 'Support' },
]

export const features = [
  { icon: '\\u26A1', title: 'Fast by default', text: 'Optimised pages that load instantly on any device and connection.' },
  { icon: '\\uD83D\\uDD12', title: 'Secure and private', text: 'Your data stays yours, with sensible defaults and clear controls.' },
  { icon: '\\uD83D\\uDCCA', title: 'Clear insights', text: 'See what is working at a glance and act on it the same day.' },
  { icon: '\\uD83E\\uDD1D', title: 'Built for teams', text: 'Share, review and approve together without the back and forth.' },
  { icon: '\\uD83D\\uDD0C', title: 'Works with your tools', text: 'Connect the apps you already use in a few clicks.' },
  { icon: '\\uD83D\\uDCAC', title: 'Real human support', text: 'Talk to a person who knows the product, any time you need.' },
]

export const testimonials = [
  { name: 'Alex Rivera', role: 'Founder, Northwind', quote: 'We launched in a week and saw results in the first month. It simply works.' },
  { name: 'Priya Shah', role: 'Operations Lead, Lumen', quote: 'The cleanest tool our team has adopted. Onboarding took an afternoon.' },
  { name: 'Jordan Kim', role: 'Director, Fieldwork', quote: 'Support answered in minutes and fixed it on the spot. Rare and appreciated.' },
]

export const plans = [
  { name: 'Starter', price: '$0', blurb: 'For trying things out.', items: ['1 project', 'Community support', 'Basic analytics'], cta: 'Get started' },
  { name: 'Pro', price: '$29', blurb: 'For growing teams.', items: ['Unlimited projects', 'Priority support', 'Advanced analytics', 'Team workspaces'], cta: 'Start free trial', featured: true },
  { name: 'Business', price: '$99', blurb: 'For larger organisations.', items: ['Everything in Pro', 'SSO and audit log', 'Dedicated manager'], cta: 'Contact sales' },
]

export const faqs = [
  { q: 'How long does setup take?', a: 'Most teams are live within an afternoon. There is nothing to install.' },
  { q: 'Can I cancel at any time?', a: 'Yes. There are no contracts and no cancellation fees.' },
  { q: 'Do you offer refunds?', a: 'If it is not right for you in the first 30 days, we will refund you in full.' },
]
"""

_APP = """import Header from './components/Header.jsx'
import Hero from './components/Hero.jsx'
import Metrics from './components/Metrics.jsx'
import Features from './components/Features.jsx'
import Testimonials from './components/Testimonials.jsx'
import Pricing from './components/Pricing.jsx'
import Faq from './components/Faq.jsx'
import Contact from './components/Contact.jsx'
import Footer from './components/Footer.jsx'

export default function App() {
  return (
    <>
      <a className="skip" href="#main">Skip to content</a>
      <Header />
      <main id="main">
        <Hero />
        <Metrics />
        <Features />
        <Testimonials />
        <Pricing />
        <Faq />
        <Contact />
      </main>
      <Footer />
    </>
  )
}
"""

_HEADER = """import { useState } from 'react'
import { site, nav } from '../content.js'

export default function Header() {
  const [open, setOpen] = useState(false)
  return (
    <header className="site-header">
      <div className="container nav">
        <a className="brand" href="#top"><img src="/favicon.svg" alt="" width="30" height="30" />{site.name}</a>
        <button className="menu-btn" aria-label="Toggle menu" aria-expanded={open} aria-controls="nav-links"
                onClick={() => setOpen(!open)}>&#9776;</button>
        <ul className={'nav-links' + (open ? ' open' : '')} id="nav-links">
          {nav.map((n) => (
            <li key={n.href}><a href={n.href} onClick={() => setOpen(false)}>{n.label}</a></li>
          ))}
          <li><a className="btn btn-primary" href="#contact" onClick={() => setOpen(false)}>Get started</a></li>
        </ul>
      </div>
    </header>
  )
}
"""

_HERO = """import { site } from '../content.js'

export default function Hero() {
  return (
    <section className="hero" id="top">
      <div className="container hero-grid">
        <div>
          <span className="eyebrow">{site.name}</span>
          <h1>{site.tagline} <span className="grad">without the busywork.</span></h1>
          <p className="lead">A fast, reliable platform that helps your team ship better work in less time. Set up in minutes, scale when you are ready.</p>
          <div className="btn-row">
            <a className="btn btn-primary" href="#contact">Start free</a>
            <a className="btn btn-ghost" href="#features">See how it works</a>
          </div>
          <div className="badges"><span>No credit card</span><span>Cancel anytime</span><span>Setup in 5 minutes</span></div>
        </div>
        <div className="panel" role="img" aria-label="Product dashboard preview">
          <div className="dots"><i /><i /><i /></div>
          <div className="stat-row">
            <div className="stat"><b>12.4k</b><small>Visitors</small></div>
            <div className="stat"><b>38%</b><small>Conversion</small></div>
            <div className="stat"><b>$84k</b><small>Revenue</small></div>
          </div>
          <div className="bars">
            {[35, 55, 45, 70, 62, 88, 100].map((h, i) => <i key={i} style={{ height: h + '%' }} />)}
          </div>
        </div>
      </div>
    </section>
  )
}
"""

_METRICS = """import { metrics } from '../content.js'

export default function Metrics() {
  return (
    <section className="section soft" aria-label="Key numbers">
      <div className="container metrics">
        {metrics.map((m) => (
          <div key={m.label}><b>{m.value}</b><span>{m.label}</span></div>
        ))}
      </div>
    </section>
  )
}
"""

_FEATURES = """import { features } from '../content.js'

export default function Features() {
  return (
    <section className="section" id="features">
      <div className="container">
        <div className="section-head">
          <span className="eyebrow">Features</span>
          <h2>Everything you need, nothing you do not</h2>
          <p className="lead">Thoughtful tools that stay out of your way and make the important work obvious.</p>
        </div>
        <div className="grid cols-3">
          {features.map((f) => (
            <article className="card" key={f.title}>
              <div className="icon" aria-hidden="true">{f.icon}</div>
              <h3>{f.title}</h3>
              <p>{f.text}</p>
            </article>
          ))}
        </div>
      </div>
    </section>
  )
}
"""

_TESTIMONIALS = """import { testimonials } from '../content.js'

const initials = (name) => name.split(' ').map((p) => p[0]).join('')

export default function Testimonials() {
  return (
    <section className="section soft" id="testimonials">
      <div className="container">
        <div className="section-head"><span className="eyebrow">Loved by teams</span><h2>What customers say</h2></div>
        <div className="grid cols-3">
          {testimonials.map((t) => (
            <figure className="card quote" style={{ margin: 0 }} key={t.name}>
              <p>&ldquo;{t.quote}&rdquo;</p>
              <div className="who"><div className="avatar">{initials(t.name)}</div><div><b>{t.name}</b><small>{t.role}</small></div></div>
            </figure>
          ))}
        </div>
      </div>
    </section>
  )
}
"""

_PRICING = """import { plans } from '../content.js'

export default function Pricing() {
  return (
    <section className="section" id="pricing">
      <div className="container">
        <div className="section-head">
          <span className="eyebrow">Pricing</span>
          <h2>Simple, honest pricing</h2>
          <p className="lead">Start free. Upgrade when it is paying for itself.</p>
        </div>
        <div className="grid cols-3">
          {plans.map((p) => (
            <div className={'card price' + (p.featured ? ' featured' : '')} key={p.name}>
              {p.featured && <span className="tag">MOST POPULAR</span>}
              <h3>{p.name}</h3>
              <div className="amount">{p.price}<small> /month</small></div>
              <p>{p.blurb}</p>
              <ul>{p.items.map((i) => <li key={i}>{i}</li>)}</ul>
              <a className={'btn ' + (p.featured ? 'btn-primary' : 'btn-ghost')} href="#contact">{p.cta}</a>
            </div>
          ))}
        </div>
      </div>
    </section>
  )
}
"""

_FAQ = """import { useState } from 'react'
import { faqs } from '../content.js'

export default function Faq() {
  const [open, setOpen] = useState(0)
  return (
    <section className="section soft" id="faq">
      <div className="container" style={{ maxWidth: 780 }}>
        <div className="section-head"><span className="eyebrow">FAQ</span><h2>Common questions</h2></div>
        {faqs.map((f, i) => (
          <details key={f.q} open={open === i} onToggle={(e) => { if (e.currentTarget.open) setOpen(i) }}>
            <summary>{f.q}</summary>
            <p>{f.a}</p>
          </details>
        ))}
      </div>
    </section>
  )
}
"""

_CONTACT = """import { useState } from 'react'
import { site } from '../content.js'

const EMAIL = /^[^@\\s]+@[^@\\s]+\\.[^@\\s]+$/

export default function Contact() {
  const [state, setState] = useState({ status: 'idle', text: '' })

  function submit(e) {
    e.preventDefault()
    const data = new FormData(e.currentTarget)
    if (!data.get('name') || !EMAIL.test(String(data.get('email') || '')) || !data.get('message')) {
      setState({ status: 'error', text: 'Please fill in your name, a valid email and a message.' })
      return
    }
    setState({ status: 'ok', text: 'Thanks! Your message is ready to send. Connect a form backend to deliver it.' })
    e.currentTarget.reset()
  }

  return (
    <section className="section" id="contact">
      <div className="container">
        <div className="cta">
          <h2>Ready to get started?</h2>
          <p className="lead">Tell {site.name} what you need and we will reply within one business day.</p>
          <form className="form" onSubmit={submit} noValidate style={{ marginTop: 28 }}>
            <label>Name<input name="name" autoComplete="name" required /></label>
            <label>Email<input name="email" type="email" autoComplete="email" required /></label>
            <label>Message<textarea name="message" required /></label>
            <button className="btn btn-primary" type="submit">Send message</button>
            <p className="form-note" role="status" aria-live="polite"
               style={{ color: state.status === 'error' ? '#fecaca' : '#a5f3fc' }}>{state.text}</p>
          </form>
        </div>
      </div>
    </section>
  )
}
"""

_FOOTER = """import { site } from '../content.js'

export default function Footer() {
  return (
    <footer className="site-footer">
      <div className="container foot">
        <div>&copy; {site.year} {site.name}. All rights reserved.</div>
        <ul>
          <li><a href="#top">Back to top</a></li>
          <li><a href="#features">Features</a></li>
          <li><a href="#pricing">Pricing</a></li>
        </ul>
      </div>
    </footer>
  )
}
"""

# The "cta" band carries a form here, so give inputs room on the dark gradient.
_EXTRA_CSS = """
.cta .form label { color: #fff; }
.cta .form input, .cta .form textarea { color: #0f172a; background: #fff; border-color: transparent; }
"""

REACT_SITE_FILES = {
    "index.html": _INDEX,
    "vite.config.js": _VITE_CONFIG,
    "public/favicon.svg": FAVICON_SVG,
    "src/main.jsx": _MAIN,
    "src/App.jsx": _APP,
    "src/content.js": _CONTENT,
    "src/styles.css": BASE_CSS + _EXTRA_CSS,
    "src/components/Header.jsx": _HEADER,
    "src/components/Hero.jsx": _HERO,
    "src/components/Metrics.jsx": _METRICS,
    "src/components/Features.jsx": _FEATURES,
    "src/components/Testimonials.jsx": _TESTIMONIALS,
    "src/components/Pricing.jsx": _PRICING,
    "src/components/Faq.jsx": _FAQ,
    "src/components/Contact.jsx": _CONTACT,
    "src/components/Footer.jsx": _FOOTER,
}
