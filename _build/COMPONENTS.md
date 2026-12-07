# Page fragment guide (YourFinB static site)

Each page is ONE file in /home/user/yourfinb.com/_build/pages/NN-slug.html. It contains ONLY a front-matter comment and the page's <section>s (no <html>, header, footer, or final CTA band – the build adds those).

```
<!--
path: /services/
title: Real estate accounting services
description: <=155 chars, plain text, for Google
nav: services        (software|services|industries|how|cases|about|none)
cta: default         (default = standard "Book a free accounting review" band appended; none = no band)
-->
```

Links: always absolute paths with trailing slash, e.g. /services/, /software/appfolio/, /case-studies/portfolio-accounting/. Booking buttons ("Book a free accounting review", "Book a 30-min call") use href="{{CAL}}" target="_blank" rel="noopener". "Get a custom quote" -> /contact/. Email {{EMAIL}} (mailto:{{EMAIL}}), phone {{PHONE}} (tel:{{PHONE_TEL}}), WhatsApp {{WA}}.

## Site map (use these exact paths)
/  home · /services/ · /industries/ · /software/ · /software/appfolio/ · /software/yardi-breeze/ · /software/yardi-voyager/ · /software/buildium-rent-manager-quickbooks-xero/ · /cam-reconciliation/ · /property-management-accounting/ · /commercial-real-estate-accounting/ · /outsourced-property-accountants/ · /why-outsource/ · /how-we-work/ · /case-studies/ · /case-studies/portfolio-accounting/ · /case-studies/cam-reconciliation/ · /case-studies/lease-accounting/ · /case-studies/multi-entity-controls/ · /case-studies/refinancing-support/ · /case-studies/financial-operations/ · /partners/ · /about/ · /contact/
Services with their own page: CAM reconciliation -> /cam-reconciliation/. Other service "Learn more" links -> /services/#<id> (give each service card on /services/ an id, e.g. id="property-accounting", "accounts-payable", "accounts-receivable", "bank-reconciliations", "month-end-close", "cam", "lease-administration", "owner-reporting", "budgeting", "multi-entity", "audit-tax", "catch-up", "back-office", "dedicated-accountant", "controller-review", "white-label"). Industry "Learn more" -> /industries/#<id> (ids: residential, commercial, multifamily, single-family, associations, mixed-use, investors, developers). Software without own page -> /software/#<id>.

## Building blocks (CSS already exists – use these classes, do not write <style>)
Hero (dark green, lattice):
```
<section class="hero"><div class="wrap"><div class="hero-grid"><div>
  <nav class="crumbs" aria-label="Breadcrumb"><a href="/">Home</a><span>/</span>Services</nav>
  <span class="pill">Optional pill</span>
  <h1>Heading</h1><p class="lead">Paragraph</p>
  <div class="hero-btns"><a class="btn btn-lime" href="{{CAL}}" target="_blank" rel="noopener">Book a free accounting review</a><a class="btn btn-ghost-w" href="/contact/">Get a custom quote</a></div>
</div>
<dl class="kv"><div><dt>Coverage</dt><dd>Full cycle, AP to reporting</dd></div>...</dl>
</div></div></section>
```
(no right column? omit the <dl> and use <div class="hero-grid" style="grid-template-columns:1fr">)

Section wrapper: `<section class="sec">` (white) | `class="sec pale"` (pale green) | `class="sec alt"` (very light) | `class="sec dark"` (dark green) | `class="sec deep"` (darkest green). Inner `<div class="wrap">`.
Section head (title left, intro right): `<div class="shead"><div><span class="eyebrow">Pill</span><h2>Title</h2></div><p>Intro</p></div>` (no intro: `class="shead solo"`).
Grids: `<div class="grid g2|g3|g4">`.
Card: `<div class="card"> <div class="ico">{{icon:house}}</div> <h3>Title</h3> <p class="sub">small subtitle</p> <p>Body</p> <ul class="ticks"><li>..</li></ul> <a class="lnk" href="/services/#cam">Learn more</a></div>` (the arrow is added automatically; don't type "→" in .lnk). Whole-card links: `<a class="card" href="..">`. Card with dark top accent: `class="card top"`. Small uppercase label inside card: `<p class="label">What we handle</p>`. Card footer line: `<p class="meta"><b>Common software:</b> AppFolio, Buildium</p>`.
Tick list anywhere: `<ul class="ticks">` (bigger: `ticks big`).
Stats strip: `<div class="stats"><div><b>Daily</b><span>caption</span></div>...x4</div>`.
Steps timeline: `<div class="steps"><div class="step"><div class="n">1</div><span class="when">Week 1</span><h3>Title</h3><p>Body</p></div>...</div>`.
Chips: `<div class="chips"><a class="chip" href="/software/appfolio/">AppFolio</a><span class="chip">MRI</span></div>`.
Split 2-col: `<div class="split">..</div>`; white box: `<div class="panel"><h3>..</h3><p>..</p></div>`.
Table: `<div class="tbl-wrap"><table class="tbl"><thead><tr><th>..</th></tr></thead><tbody><tr><td>..</td></tr></tbody></table></div>` (highlight row/cell: class="hl").
Results/figures: `<div class="results"><div><b>12 days</b><span>caption</span></div></div>`.
Quote: `<blockquote class="quote">Text<cite>Name, role</cite></blockquote>`.
Dark list card items: `<span class="tl-pill">Daily</span><ul class="list-lines"><li>..</li></ul>`.
Big stat cards on dark: wrap grid in `<div class="grid g2 big-cards">`, each card `<div class="card"><small>Eyebrow</small><b>Title</b><p>desc</p></div>`.
Team placeholders: `<div class="grid g4 team"><div class="card"><div class="ph">{{icon:user}}</div><h3>Name</h3><p>Role</p></div></div>`.
FAQ:
```
<section class="sec"><div class="wrap faq"><div><h2>Questions we get asked</h2><p class="intro">Anything else, ask on the call or email <a href="mailto:{{EMAIL}}">{{EMAIL}}</a>.</p></div>
<div class="qa"><details><summary>Question?</summary><p>Answer.</p></details>...</div></div></section>
```
Cost calculator: `<section class="sec"><div class="wrap"><div class="shead"><h2>What a property accountant really costs you</h2><p>..</p></div>{{calculator}}</div></section>`
Forms: `<form class="form" id="enquiry" novalidate>` with `<div class="row">` for 2 columns, `<label>Label<input name="Name" required></label>`, `<label class="chk"><input type="checkbox" name="..">text</label>`, submit `<button class="btn btn-dark" type="submit">..</button><p class="form-msg" role="status"></p>`. (Submitting opens the visitor's email app addressed to info@yourfinb.com – note that under the button.)

## Icons ({{icon:NAME}})
house building apartments homes city construct card doc doc-lines bank calendar house-plus chart pie org search refresh users user trend shield lock clock handshake globe mail phone chat layers tag briefcase check star scale coins key list target flag plug swap pen

## Copy rules
- Use the transcript wording VERBATIM (it is approved copy). Keep British/US spelling exactly as in the transcript.
- FAQ answers are missing in the mockup (accordions closed). Write short factual answers (1–3 sentences) using ONLY facts stated elsewhere on the site: works inside client's existing software, named access the client controls, data stays in their system, preparer + reviewer on every reconciliation, named accountant + trained back-up, free 30-minute review then written proposal, fixed monthly fee quoted after the review, start in about four weeks / about 2 weeks for AppFolio, regions US/Canada/UK/Australia/Europe, not a licensed public accounting firm: does not issue audit opinions or sign tax returns, works alongside external accountant/auditor. Never invent prices, numbers, certifications or guarantees.
- Write valid, tidy HTML. No inline styles except the single hero-grid override above. No <script>.
