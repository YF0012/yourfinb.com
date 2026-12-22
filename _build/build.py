#!/usr/bin/env python3
"""Builds the static YourFinB site from page fragments in _build/pages/.

Each fragment starts with a front-matter comment:
<!--
path: /services/            (output URL path; "/" for home)
title: Page title           (browser tab title; " | YourFinB" is appended unless home)
description: Meta description
nav: software|services|industries|how|cases|about|none   (which top-nav item is active)
cta: default|none           (append the standard "Book a free accounting review" band)
-->
followed by the page's <section> elements.

Tokens available inside fragments:
  {{icon:NAME}}      inline SVG icon (see ICONS)
  {{calculator}}     the in-house cost calculator section body
  {{cta}}            the standard call-to-action band (normally added automatically)
  {{CAL}} {{WA}} {{EMAIL}} {{PHONE}} {{PHONE_TEL}}
Run:  python3 _build/build.py
"""
import os, re, sys, html

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
B = os.path.join(ROOT, '_build')
CAL = 'https://cal.com/your-finb/30min'
WA = 'https://wa.me/19143862264?text=Hi%20YourFinB%2C%20I%27d%20like%20to%20book%20a%20free%20accounting%20review.'
EMAIL = 'info@yourfinb.com'
PHONE = '+1 914-386-2264'
PHONE_TEL = '+19143862264'
SITE = 'https://yourfinb.com'

P = '<svg viewBox="0 0 24 24" aria-hidden="true">%s</svg>'
ICONS = {
 'house': '<path d="M3 11l9-7 9 7"/><path d="M5 10v10h14V10"/><path d="M10 20v-6h4v6"/>',
 'building': '<rect x="4" y="3" width="16" height="18" rx="1.5"/><path d="M8 7h2M14 7h2M8 11h2M14 11h2M8 15h2M14 15h2M10 21v-3h4v3"/>',
 'apartments': '<rect x="3" y="7" width="8" height="14" rx="1"/><rect x="13" y="3" width="8" height="18" rx="1"/><path d="M6 11h2M6 15h2M16 7h2M16 11h2M16 15h2"/>',
 'homes': '<path d="M2 12l5-4 5 4v8H2z"/><path d="M12 12l5-4 5 4v8h-10"/><path d="M6 20v-3h2v3M16 20v-3h2v3"/>',
 'city': '<path d="M3 21h18"/><rect x="4" y="9" width="5" height="12"/><rect x="10" y="4" width="5" height="17"/><rect x="16" y="12" width="4" height="9"/>',
 'construct': '<path d="M3 21h18M6 21V9l6-5 6 5v12"/><path d="M9 21v-5h6v5M3 9h18"/>',
 'card': '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 10h18M7 15h4"/>',
 'doc': '<path d="M6 3h9l4 4v14H6z"/><path d="M15 3v4h4"/>',
 'doc-lines': '<path d="M6 3h9l4 4v14H6z"/><path d="M9 12h7M9 16h7M9 8h3"/>',
 'bank': '<path d="M3 10l9-6 9 6"/><path d="M5 10v8M9 10v8M15 10v8M19 10v8M3 21h18M3 18h18"/>',
 'calendar': '<rect x="3" y="5" width="18" height="16" rx="2"/><path d="M3 10h18M8 3v4M16 3v4M9 15l2 2 4-4"/>',
 'house-plus': '<path d="M3 11l9-7 9 7"/><path d="M5 10v10h14V10"/><path d="M12 12v6M9 15h6"/>',
 'chart': '<path d="M4 20V10M10 20V4M16 20v-7M22 20H2"/>',
 'pie': '<path d="M12 3a9 9 0 1 0 9 9h-9z"/><path d="M15 3.5A9 9 0 0 1 20.5 9H15z"/>',
 'org': '<rect x="9" y="3" width="6" height="5" rx="1"/><rect x="3" y="16" width="6" height="5" rx="1"/><rect x="15" y="16" width="6" height="5" rx="1"/><path d="M12 8v4M6 16v-4h12v4"/>',
 'search': '<circle cx="11" cy="11" r="7"/><path d="M21 21l-5-5M8.5 11l2 2 3.5-3.5"/>',
 'refresh': '<path d="M20 12a8 8 0 0 1-14 5.3M4 12a8 8 0 0 1 14-5.3"/><path d="M18 3v4h-4M6 21v-4h4"/>',
 'users': '<circle cx="9" cy="8" r="3.5"/><path d="M2.5 20c.8-3.6 3.5-5.5 6.5-5.5s5.7 1.9 6.5 5.5"/><circle cx="17" cy="9" r="2.5"/><path d="M17 14c2.2 0 3.8 1.4 4.5 4"/>',
 'user': '<circle cx="12" cy="8" r="4"/><path d="M4 21c1-4.5 4.5-7 8-7s7 2.5 8 7"/>',
 'trend': '<path d="M3 17l6-6 4 4 8-8"/><path d="M15 7h6v6"/>',
 'shield': '<path d="M12 3l8 3v6c0 4.5-3.4 8.3-8 9-4.6-.7-8-4.5-8-9V6z"/><path d="M8.5 12l2.5 2.5 4.5-5"/>',
 'lock': '<rect x="5" y="11" width="14" height="10" rx="2"/><path d="M8 11V8a4 4 0 0 1 8 0v3"/>',
 'clock': '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
 'handshake': '<path d="M3 12l4-4 5 3 5-3 4 4"/><path d="M7 8l-4 4 6 6 3-3M17 8l4 4-6 6-3-3"/>',
 'globe': '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c3 3.2 3 14.8 0 18M12 3c-3 3.2-3 14.8 0 18"/>',
 'mail': '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 7l9 6 9-6"/>',
 'phone': '<path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2"/>',
 'chat': '<path d="M4 5h16v11H8l-4 4z"/><path d="M8 9h8M8 12h5"/>',
 'layers': '<path d="M12 3l9 5-9 5-9-5z"/><path d="M3 13l9 5 9-5"/>',
 'tag': '<path d="M3 12V4a1 1 0 0 1 1-1h8l9 9-9 9z"/><circle cx="8" cy="8" r="1.8"/>',
 'briefcase': '<rect x="3" y="7" width="18" height="13" rx="2"/><path d="M9 7V5a2 2 0 0 1 2-2h2a2 2 0 0 1 2 2v2M3 13h18"/>',
 'check': '<circle cx="12" cy="12" r="9"/><path d="M8 12.5l3 3 5-6"/>',
 'star': '<path d="M12 3.5l2.6 5.3 5.9.9-4.25 4.15 1 5.85L12 17l-5.25 2.7 1-5.85L3.5 9.7l5.9-.9z"/>',
 'scale': '<path d="M12 3v18M5 21h14M5 7h14"/><path d="M5 7l-3 6a3 3 0 0 0 6 0zM19 7l-3 6a3 3 0 0 0 6 0z"/>',
 'coins': '<ellipse cx="9" cy="7" rx="6" ry="3"/><path d="M3 7v4c0 1.7 2.7 3 6 3s6-1.3 6-3V7"/><path d="M9 14v3c0 1.7 2.7 3 6 3s6-1.3 6-3v-4c0-1.7-2.7-3-6-3"/>',
 'key': '<circle cx="8" cy="15" r="4"/><path d="M11 12l9-9M16 7l3 3M14 9l2 2"/>',
 'list': '<path d="M9 6h12M9 12h12M9 18h12"/><path d="M4 6l1 1 2-2M4 12l1 1 2-2M4 18l1 1 2-2"/>',
 'target': '<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="5"/><circle cx="12" cy="12" r="1.5"/>',
 'flag': '<path d="M5 21V4M5 4h11l-2 4 2 4H5"/>',
 'plug': '<path d="M9 2v6M15 2v6M7 8h10v4a5 5 0 0 1-10 0zM12 17v5"/>',
 'swap': '<path d="M4 8h14l-4-4M20 16H6l4 4"/>',
 'pen': '<path d="M4 20l4-1 11-11-3-3L5 16z"/><path d="M14 6l3 3"/>',
}
def icon(name):
    return P % ICONS.get(name, ICONS['check'])

SOFTWARE_MENU = [('/software/', 'All software we work in', 'AppFolio, Yardi, Buildium and more'),
                 ('/software/appfolio/', 'AppFolio', 'Residential and mixed-use managers'),
                 ('/software/yardi-breeze/', 'Yardi Breeze', 'Full close, CAM and reporting'),
                 ('/software/yardi-voyager/', 'Yardi Voyager', 'Close support for larger portfolios'),
                 ('/software/buildium-rent-manager-quickbooks-xero/', 'Buildium, Rent Manager, QuickBooks, Xero', 'Clean monthly books for growing portfolios')]
SERVICES_MENU = [('/services/', 'All accounting services', '16 services, one team'),
                 ('/property-management-accounting/', 'Property management accounting', 'Trust accounts and owner statements'),
                 ('/commercial-real-estate-accounting/', 'Commercial real estate accounting', 'Leases, recoveries and lenders'),
                 ('/cam-reconciliation/', 'CAM reconciliation', 'Lease-by-lease true-ups'),
                 ('/outsourced-property-accountants/', 'Outsourced property accountants', 'A dedicated accountant on your team'),
                 ('/why-outsource/', 'Why outsource', 'Cost, continuity and control'),
                 ('/partners/', 'White-label for firms', 'Capacity for CPA and consulting firms')]
CHEV = '<svg viewBox="0 0 12 12" aria-hidden="true"><path d="M2.5 4.5L6 8l3.5-3.5" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/></svg>'

def dd(key, label, items, cur):
    links = ''.join('<a href="%s">%s<small>%s</small></a>' % (h, t, s) for h, t, s in items[1:])
    links += '<a class="dd-all" href="%s">%s →</a>' % (items[0][0], items[0][1])
    return ('<div class="dd%s" data-dd><button type="button" aria-expanded="false">%s %s</button><div class="dd-panel" role="menu">%s</div></div>'
            % (' cur' if cur == key else '', label, CHEV, links))

def header(cur):
    def a(href, label, key):
        return '<a href="%s"%s>%s</a>' % (href, ' aria-current="page"' if cur == key else '', label)
    nav = (dd('software', 'Software', SOFTWARE_MENU, cur) + dd('services', 'Services', SERVICES_MENU, cur) +
           a('/industries/', 'Industries', 'industries') + a('/how-we-work/', 'How we work', 'how') +
           a('/case-studies/', 'Case studies', 'cases') + a('/about/', 'About', 'about'))
    sub = lambda items: ''.join('<a href="%s">%s</a>' % (h, t) for h, t, _ in items)
    mnav = ('<div class="mnav" id="mnav"><details><summary>Software</summary><div class="sub">%s</div></details>'
            '<details><summary>Services</summary><div class="sub">%s</div></details>'
            '<a href="/industries/">Industries</a><a href="/how-we-work/">How we work</a><a href="/case-studies/">Case studies</a>'
            '<a href="/about/">About</a><a href="/contact/">Contact</a>'
            '<a class="btn btn-dark" href="%s" target="_blank" rel="noopener">Book a free accounting review</a></div>') % (sub(SOFTWARE_MENU), sub(SERVICES_MENU), CAL)
    return ('<a class="skip" href="#main">Skip to content</a><header class="hdr"><div class="wrap">'
            '<a class="brand" href="/" aria-label="YourFinB home"><img src="/assets/logo.webp" alt="YourFinB – Your Finance Buddy" width="133" height="40"></a>'
            '<nav class="nav" aria-label="Main">%s</nav>'
            '<a class="btn btn-ghost btn-sm hdr-cta hdr-contact"%s href="/contact/">Contact us</a>'
            '<a class="btn btn-dark btn-sm hdr-cta" href="%s" target="_blank" rel="noopener">Book a free accounting review</a>'
            '<button class="burger" type="button" aria-expanded="false" aria-controls="mnav" aria-label="Open menu"><span></span><span></span><span></span></button>'
            '</div>%s</header>') % (nav, ' aria-current="page"' if cur == 'contact' else '', CAL, mnav)

CTA = ('<section class="cta"><div class="wrap"><div><h2>Book a free accounting review</h2>'
       '<p>A 30-minute screen share of your books in the software you use. We follow up with a written list of recommendations and, if you wish, a proposal for ongoing support.</p></div>'
       '<div class="hero-btns"><a class="btn btn-lime" href="%s" target="_blank" rel="noopener">Book a free accounting review</a>'
       '<a class="btn btn-ghost-w" href="/contact/">Get a custom quote</a></div></div></section>') % CAL

def footer():
    col = lambda items: '<ul>%s</ul>' % ''.join('<li><a href="%s">%s</a></li>' % x for x in items)
    sw = [('/software/', 'All software we work in'), ('/software/appfolio/', 'AppFolio'),
          ('/software/buildium-rent-manager-quickbooks-xero/', 'Buildium, Rent Manager, QuickBooks, Xero'),
          ('/software/yardi-breeze/', 'Yardi Breeze'), ('/software/yardi-voyager/', 'Yardi Voyager')]
    sv = [('/services/', 'All accounting services'), ('/why-outsource/', 'Why outsource'), ('/cam-reconciliation/', 'CAM reconciliation'),
          ('/property-management-accounting/', 'Property management accounting'), ('/commercial-real-estate-accounting/', 'Commercial real estate accounting'),
          ('/outsourced-property-accountants/', 'Outsourced property accountants'), ('/partners/', 'White-label for firms'),
          ('/industries/', 'Industries'), ('/how-we-work/', 'How we work'), ('/case-studies/', 'Case studies'), ('/about/', 'About')]
    tk = '<ul><li><a href="%s" target="_blank" rel="noopener">Book a 30-min call</a></li><li><a href="tel:%s">%s</a></li><li><a href="mailto:%s">%s</a></li><li><a href="%s" target="_blank" rel="noopener">WhatsApp</a></li><li><a href="/contact/">Contact page</a></li></ul>' % (CAL, PHONE_TEL, PHONE, EMAIL, EMAIL, WA)
    return ('<footer class="ftr"><div class="wrap"><div class="ftr-grid"><div><img src="/assets/logo-white.png" alt="YourFinB" width="133" height="40" loading="lazy">'
            '<p>Outsourced accounting and finance for real estate and property management companies.</p>'
            '<address>YourFinB LLC<br>30 N Gould St, Ste N, Sheridan, WY 82801, USA</address></div>'
            '<div><h4>Software</h4>%s</div><div><h4>Services</h4>%s</div><div><h4>Talk to us</h4>%s</div></div>'
            '<p class="legal">© 2026 YourFinB LLC. YourFinB is not a licensed public accounting firm and does not issue audit opinions or sign tax returns; we work alongside your external accountant or auditor. Product names such as Yardi, AppFolio, Buildium, Rent Manager, Entrata, RealPage, MRI, Propertyware, ResMan, QuickBooks and Xero are trademarks of their respective owners. YourFinB is independent and not affiliated with or endorsed by them.</p>'
            '</div></footer>') % (col(sw), col(sv), tk)

WA_SVG = '<svg viewBox="0 0 32 32" aria-hidden="true"><path d="M16 3.2A12.8 12.8 0 0 0 5 22.5L3.3 28.8l6.4-1.7A12.8 12.8 0 1 0 16 3.2zm0 23.3c-2 0-3.9-.5-5.6-1.5l-.4-.2-3.8 1 1-3.7-.3-.4A10.5 10.5 0 1 1 16 26.5zm5.8-7.9c-.3-.2-1.9-.9-2.2-1-.3-.1-.5-.2-.7.2l-1 1.2c-.2.2-.4.2-.7.1a8.6 8.6 0 0 1-4.3-3.7c-.3-.6.3-.5.9-1.7.1-.2 0-.4 0-.6l-1-2.4c-.3-.6-.5-.5-.7-.5h-.6a1.2 1.2 0 0 0-.9.4 3.6 3.6 0 0 0-1.1 2.7 6.3 6.3 0 0 0 1.3 3.3 14.4 14.4 0 0 0 5.5 4.9c2 .9 2.8.9 3.8.8.6-.1 1.9-.8 2.2-1.5.3-.7.3-1.4.2-1.5-.1-.2-.3-.3-.6-.4z"/></svg>'

CALC = open(os.path.join(B, 'calculator.html'), encoding='utf-8').read() if os.path.exists(os.path.join(B, 'calculator.html')) else ''

# Google tag (Google Analytics), placed right after <head> on every page.
GTAG = ('<script async src="https://www.googletagmanager.com/gtm.js?id=GTM-5STXMKDX"></script>'
        '<script>window.dataLayer=window.dataLayer||[];function gtag(){dataLayer.push(arguments);}gtag(\'js\',new Date());</script>')

def render(frag):
    m = re.match(r'\s*<!--(.*?)-->', frag, re.S)
    if not m: raise SystemExit('missing front matter')
    meta = dict((k.strip(), v.strip()) for k, v in (l.split(':', 1) for l in m.group(1).strip().splitlines() if ':' in l))
    body = frag[m.end():]
    body = re.sub(r'(<section class="hero[^"]*">)', r'\1<span class="orb o1" aria-hidden="true"></span><span class="orb o2" aria-hidden="true"></span>', body)
    body = re.sub(r'\{\{icon:([\w-]+)\}\}', lambda x: icon(x.group(1)), body)
    for k, v in {'{{calculator}}': CALC, '{{cta}}': CTA, '{{CAL}}': CAL, '{{WA}}': WA, '{{EMAIL}}': EMAIL, '{{PHONE}}': PHONE, '{{PHONE_TEL}}': PHONE_TEL}.items():
        body = body.replace(k, v)
    if meta.get('cta', 'default') != 'none' and '<section class="cta"' not in body:
        body += CTA
    path = meta['path']
    title = meta['title'] if path == '/' else meta['title'] + ' | YourFinB'
    desc = html.escape(meta.get('description', ''), quote=True)
    head = ('<!doctype html><html lang="en"><head>' + GTAG + '<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">'
            '<title>%s</title><meta name="description" content="%s"><link rel="canonical" href="%s%s">'
            '<meta property="og:type" content="website"><meta property="og:title" content="%s"><meta property="og:description" content="%s"><meta property="og:url" content="%s%s"><meta property="og:image" content="%s/assets/og.png">'
            '<meta name="theme-color" content="#06402A"><link rel="icon" href="/assets/favicon.png">'
            '<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
            '<link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap" rel="stylesheet">'
            '<link rel="stylesheet" href="/assets/styles.css?v=%s"><script>try{var n=performance.getEntriesByType("navigation")[0];if(sessionStorage.getItem("fb-intro")&&!(n&&n.type==="reload"))document.documentElement.classList.add("seen")}catch(e){}</script></head><body>'
            '<div id="intro" aria-hidden="true"><div class="lw"><img class="lm" src="/assets/logo-mark.png" alt="" width="86" height="96"><div class="lt"><img src="/assets/logo-text.png" alt="" width="210" height="60"></div></div></div>') % (
        html.escape(title), desc, SITE, path, html.escape(title), desc, SITE, path, SITE, VER)
    page = (head + header(meta.get('nav', 'none')) + '<main id="main">' + body + '</main>' + footer() +
            '<a class="fab" href="%s" target="_blank" rel="noopener" aria-label="Chat with us on WhatsApp">%s</a>' % (WA, WA_SVG) +
            '<script src="/assets/site.js?v=%s" defer></script></body></html>' % VER)
    out = os.path.join(ROOT, path.strip('/'), 'index.html') if path != '/' else os.path.join(ROOT, 'index.html')
    if path == '/404/': out = os.path.join(ROOT, '404.html')
    os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out, 'w', encoding='utf-8').write(page)
    return path

import hashlib
VER = hashlib.md5((open(os.path.join(B, 'styles.css'), 'rb').read() + open(os.path.join(B, 'site.js'), 'rb').read())).hexdigest()[:8]

if __name__ == '__main__':
    import shutil
    shutil.copy(os.path.join(B, 'styles.css'), os.path.join(ROOT, 'assets', 'styles.css'))
    shutil.copy(os.path.join(B, 'site.js'), os.path.join(ROOT, 'assets', 'site.js'))
    done = []
    for f in sorted(os.listdir(os.path.join(B, 'pages'))):
        if f.endswith('.html'):
            done.append(render(open(os.path.join(B, 'pages', f), encoding='utf-8').read()))
    urls = [p for p in done if p != '/404/']
    open(os.path.join(ROOT, 'sitemap.xml'), 'w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">%s</urlset>\n' % ''.join('<url><loc>%s%s</loc></url>' % (SITE, u) for u in urls))
    open(os.path.join(ROOT, 'robots.txt'), 'w').write('User-agent: *\nAllow: /\nSitemap: %s/sitemap.xml\n' % SITE)
    print('built', len(done), 'pages')
