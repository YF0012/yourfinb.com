#!/usr/bin/env python3
"""Builds the static YourFinB site.

Pages are defined as Python data in _build/content/*.py (each module exposes PAGES,
a list of lib.page(...) dicts). Components live in _build/lib.py.
Output: <path>/index.html at the repo root, plus sitemap.xml, robots.txt and vercel.json redirects.
Run:  python3 _build/build.py
"""
import os, re, sys, json, html, hashlib, importlib, shutil

B = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(B)
sys.path.insert(0, B)
from lib import *  # noqa

VER = hashlib.md5(open(os.path.join(B, 'styles.css'), 'rb').read() + open(os.path.join(B, 'site.js'), 'rb').read()).hexdigest()[:8]
CHEV = '<svg viewBox="0 0 12 12" aria-hidden="true"><path d="M2.5 4.5L6 8l3.5-3.5" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"/></svg>'

def dd(key, label, items, all_href, all_label, cur):
    links = ''.join('<a href="%s">%s</a>' % (h, t) for h, t, _ in items) + '<a class="all" href="%s">%s &rarr;</a>' % (all_href, all_label)
    return ('<div class="dd" data-dd><button type="button" aria-expanded="false"%s>%s %s</button><div class="dd-panel">%s</div></div>'
            % (' class="cur"' if cur == key else '', label, CHEV, links))

ABOUT_MENU = [('/about/', 'About Us', ''), ('/about/our-office/', 'Our Office', ''), ('/how-we-work/', 'How We Work and Pricing', '')]

def header(cur):
    a = lambda href, label, key: '<a href="%s"%s>%s</a>' % (href, ' aria-current="page"' if cur == key else '', label)
    nav = (a('/', 'Home', 'home') + dd('solutions', 'Solutions', SOLUTIONS, '/solutions/', 'All solutions', cur)
           + dd('industries', 'Industries', INDUSTRIES, '/industries/', 'All industries', cur)
           + dd('software', 'Software Expertise', SOFTWARE, '/software/', 'All platforms', cur)
           + a('/case-studies/', 'Case Studies', 'cases') + a('/insights/', 'Insights', 'insights')
           + dd('about', 'About Us', ABOUT_MENU, '/contact/', 'Contact us', cur) + a('/contact/', 'Contact', 'contact'))
    sub = lambda items, h, l: ''.join('<a href="%s">%s</a>' % (x[0], x[1]) for x in items) + '<a href="%s">%s</a>' % (h, l)
    mnav = ('<div class="mnav" id="mnav"><a href="/">Home</a>'
            '<details><summary>Solutions</summary><div class="sub">%s</div></details>'
            '<details><summary>Industries</summary><div class="sub">%s</div></details>'
            '<details><summary>Software Expertise</summary><div class="sub">%s</div></details>'
            '<a href="/case-studies/">Case Studies</a><a href="/insights/">Insights</a><details><summary>About Us</summary><div class="sub"><a href="/about/">About Us</a><a href="/about/our-office/">Our Office</a><a href="/how-we-work/">How We Work and Pricing</a></div></details>'
            '<a href="/contact/">Contact</a>%s</div>') % (
        sub(SOLUTIONS, '/solutions/', 'All solutions'), sub(INDUSTRIES, '/industries/', 'All industries'),
        sub(SOFTWARE, '/software/', 'All platforms'), btn('Book a consultation', CAL, 'navy'))
    return ('<a class="skip" href="#main">Skip to content</a><header class="hdr"><div class="wrap">'
            '<a class="brand" href="/" aria-label="YourFinB home"><img src="/assets/logo.svg?v=1" alt="YourFinB, Your Finance Buddy" width="166" height="50"></a>'
            '<nav class="nav" aria-label="Main">%s</nav>%s'
            '<button class="burger" type="button" aria-expanded="false" aria-controls="mnav" aria-label="Open menu"><span></span><span></span><span></span></button>'
            '</div>%s</header>') % (nav, btn('Book a consultation', CAL, 'navy'), mnav)

CTA = ('<section class="cta"><div class="wrap"><div><h2>Tell us how your books are set up today</h2>'
       '<p>A 30-minute call with YourFinB. Bring your property count, entities and software, and we will tell you plainly whether we are a fit.</p></div>'
       '%s</div></section>') % std_btns()

def footer():
    col = lambda items: '<ul>%s</ul>' % ''.join('<li><a href="%s">%s</a></li>' % (x[0], x[1]) for x in items)
    return ('<footer class="ftr"><div class="wrap"><div class="ftr-grid"><div>'
            '<img src="/assets/logo-white.svg?v=1" alt="YourFinB" width="152" height="46" loading="lazy">'
            '<p>Outsourced accounting and finance team for US real estate owners, operators, managers and lenders.</p>'
            '<p><a href="mailto:%s">%s</a><br><a href="tel:%s">%s</a></p>'
            '<div class="addrs"><div class="addr"><small>Registered office &middot; USA</small>YourFinB LLC, a Wyoming limited liability company<br>%s</div>'
            '<div class="addr"><small>India office</small>%s</div></div></div>'
            '<div><h4>Solutions</h4>%s</div><div><h4>Industries</h4>%s</div><div><h4>Software</h4>%s</div><div><h4>Company</h4>%s</div></div>'
            '<p class="disc">YourFinB is an outsourced accounting and finance firm. It is not a licensed US CPA firm and does not provide audit, review, attest, legal or investment advisory services. Tax returns and attest engagements remain with your CPA.</p>'
            '<div class="ftr-bot"><span>&copy; 2026 YourFinB LLC. All rights reserved.</span><nav aria-label="Legal">'
            '<a href="/privacy-policy/">Privacy Policy</a><a href="/terms-of-use/">Terms of Use</a>'
            '<a href="/data-protection/">Data Protection and Confidentiality</a><a href="/sitemap/">Sitemap</a></nav></div>'
            '</div></footer>') % (EMAIL, EMAIL, PHONE_TEL, PHONE, REG_ADDR, IN_ADDR,
                                   col(SOLUTIONS), col(INDUSTRIES), col(SOFTWARE + [('/software/', 'All platforms')]), col(COMPANY))

# Key phrase in each page's H1 gets an animated marker highlight
HL = {
 '/': 'US real estate', '/about/': 'Chartered Accountant', '/about/our-office/': 'our office', '/case-studies/': 'US commercial real estate',
 '/case-studies/multi-entity-commercial-portfolio/': 'Multi-entity accounting',
 '/case-studies/property-accounting-and-cam/': 'CAM reconciliations',
 '/case-studies/refinancing-support/': 'ten-property commercial refinancing',
 '/contact/': 'confidential consultation', '/data-protection/': 'Data protection',
 '/how-we-work/': 'Scope-based engagements', '/industries/commercial-real-estate/': 'Commercial real estate accounting',
 '/industries/': 'we know well', '/industries/property-management-companies/': 'property management companies',
 '/industries/real-estate-developers/': 'real estate developers', '/industries/real-estate-lending/': 'private real estate lenders',
 '/industries/real-estate-private-equity/': 'real estate private equity', '/industries/residential-and-multifamily/': 'Residential and multifamily',
 '/insights/common-yardi-accounting-mistakes/': 'Yardi accounting mistakes', '/insights/cre-financial-reporting-owners-lenders/': 'owners and lenders',
 '/insights/how-cam-reconciliations-work/': 'CAM reconciliations', '/insights/': 'real estate owners',
 '/insights/month-end-close-checklist/': 'month-end close', '/insights/multi-property-multi-entity-accounting/': 'multiple properties and entities',
 '/insights/property-level-month-end-close/': 'property-level month-end close', '/insights/sample-cam-reconciliation/': 'CAM reconciliation',
 '/insights/sample-reporting-package/': 'reporting package', '/insights/tenant-improvements-landlord-accounting/': 'tenant improvements',
 '/insights/when-to-outsource-property-accounting/': 'outsource', '/privacy-policy/': 'Privacy',
 '/software/buildium/': 'Buildium', '/software/rent-manager/': 'Rent Manager', '/software/entrata/': 'Entrata', '/software/realpage/': 'RealPage',
 '/software/mri/': 'MRI Software', '/software/propertyware/': 'Propertyware', '/software/resman/': 'ResMan', '/software/netsuite/': 'NetSuite', '/software/zoho-books/': 'Zoho Books',
 '/sitemap/': 'Sitemap', '/software/appfolio/': 'AppFolio', '/software/': 'software you already use',
 '/software/quickbooks/': 'QuickBooks Online', '/software/sage-intacct/': 'Sage Intacct', '/software/xero/': 'Xero',
 '/software/yardi/breeze-health-check/': 'Yardi Breeze health check', '/software/yardi/': 'Yardi Breeze and Yardi Voyager',
 '/solutions/accounting-cleanup-and-migration/': 'reconciled starting point', '/solutions/acquisition-accounting/': 'from day one',
 '/solutions/cam-reconciliation/': 'lease by lease', '/solutions/financial-controller-services/': 'reviewed, documented and on time',
 '/solutions/fractional-cfo-services/': 'forecasts, budgets and decisions', '/solutions/': 'US real estate',
 '/solutions/multi-entity-accounting/': 'every LLC clean', '/solutions/outsourced-property-accounting/': 'right every month',
 '/solutions/real-estate-financial-modeling/': 'tie back to your actual numbers', '/solutions/real-estate-financial-reporting/': 'without a follow-up call',
 '/solutions/white-label-accounting/': 'adds capacity to your firm', '/terms-of-use/': 'Terms',
}
MISSING_HL = []

def highlight(path, body):
    ph = HL.get(path)
    if not ph:
        return body
    a = body.find('<h1'); b = body.find('</h1>', a)
    if a < 0 or b < 0 or ph not in body[a:b]:
        MISSING_HL.append(path); return body
    h = body[a:b]
    k = h.find(ph) + len(ph)
    while k < len(h) and h[k] in ',.;:!?': k += 1  # keep trailing punctuation with the last word
    j = h.find(ph)
    h = h[:j] + '<mark class="hl">%s</mark>' % h[j:k] + h[k:]
    return body[:a] + words(h) + body[b:]

def words(h):
    # wrap each word of the H1 in a span so it can be revealed one by one
    gt = h.index('>') + 1
    parts = re.split(r'(<[^>]+>)', h[gt:])
    n = 0; out = []
    for part in parts:
        if part.startswith('<'):
            out.append(part); continue
        for tok in re.split(r'(\s+)', part):
            if tok and not tok.isspace():
                out.append('<span class="w" style="--i:%d">%s</span>' % (n, tok)); n += 1
            else:
                out.append(tok)
    tag = h[:gt]
    tag = tag[:-1] + ' style="--n:%d">' % n if 'style=' not in tag else tag
    return tag + ''.join(out)

# Photo on the right side of banners that have no fact panel
PIC = {
 '/about/': ('about-office', 'Bright open-plan office with a long meeting table'),
 '/about/our-office/': ('office-hero', 'The founder&rsquo;s cabin at the YourFinB office'),
 '/how-we-work/': ('desk-notes', 'Accountant making notes at a desk'),
 '/contact/': ('handshake', 'Two people shaking hands'),
 '/data-protection/': ('signing', 'Signing a confidentiality agreement'),
 '/insights/': ('laptop-report', 'Laptop showing a financial report'),
 '/insights/how-cam-reconciliations-work/': ('papers-calc', 'Statements and a calculator on a desk'),
 '/insights/cre-financial-reporting-owners-lenders/': ('laptop-report', 'Laptop showing a financial report'),
 '/insights/tenant-improvements-landlord-accounting/': ('signing', 'Reviewing a lease document'),
 '/insights/month-end-close-checklist/': ('desk-notes', 'Working through a checklist at a desk'),
 '/insights/multi-property-multi-entity-accounting/': ('dashboard', 'Financial dashboard on a screen'),
 '/insights/when-to-outsource-property-accounting/': ('about-office', 'Modern office'),
 '/insights/common-yardi-accounting-mistakes/': ('forms-calc', 'Accounting forms and a calculator'),
 '/insights/sample-reporting-package/': ('dashboard', 'Financial dashboard on a screen'),
 '/insights/property-level-month-end-close/': ('papers-calc', 'Statements and a calculator on a desk'),
 '/insights/sample-cam-reconciliation/': ('forms-calc', 'Statements and a calculator'),
 '/case-studies/': ('towers-blue', 'Glass office towers against a blue sky'),
 '/case-studies/multi-entity-commercial-portfolio/': ('case-multi', 'Commercial office buildings'),
 '/case-studies/property-accounting-and-cam/': ('case-cam', 'Commercial property'),
 '/case-studies/refinancing-support/': ('case-refi', 'City skyline'),
}

def add_pic(path, body):
    if path not in PIC: return body
    a = body.find('<section class="hero"><div class="wrap">')
    if a < 0 or 'hero-grid' in body[a:body.find('</section>', a)]: return body
    a2 = a + len('<section class="hero"><div class="wrap">')
    b = body.find('</div></section>', a2)
    img, alt = PIC[path]
    fig = ('<figure class="hero-pic"><img src="/assets/img/%s.webp?v=2" alt="%s" width="1000" height="667" '
           'fetchpriority="high" decoding="async"></figure>' % (img, alt))
    body = body[:a] + '<section class="hero has-pic"><div class="wrap">' + body[a2:]
    a2 = a + len('<section class="hero has-pic"><div class="wrap">')
    b = body.find('</div></section>', a2)
    return body[:a2] + '<div class="hero-grid pic"><div>' + body[a2:b] + '</div>' + fig + '</div>' + body[b:]

# Google Tag Manager (container GTM-5STXMKDX, which loads Google Analytics), on every page.
GTM_ID = 'GTM-5STXMKDX'
GTM_HEAD = ("<script>(function(w,d,s,l,i){w[l]=w[l]||[];w[l].push({'gtm.start':new Date().getTime(),event:'gtm.js'});"
            "var f=d.getElementsByTagName(s)[0],j=d.createElement(s),dl=l!='dataLayer'?'&l='+l:'';j.async=true;"
            "j.src='https://www.googletagmanager.com/gtm.js?id='+i+dl;f.parentNode.insertBefore(j,f);"
            "})(window,document,'script','dataLayer','%s');</script>" % GTM_ID)
GTM_BODY = ('<noscript><iframe src="https://www.googletagmanager.com/ns.html?id=%s" height="0" width="0" '
            'style="display:none;visibility:hidden"></iframe></noscript>' % GTM_ID)

NO_POPUP = ('/contact/', '/software/yardi/breeze-health-check/', '/privacy-policy/', '/terms-of-use/', '/data-protection/', '/sitemap/', '/404/')

def popup():
    return ('<div class="pop" id="pop" role="dialog" aria-modal="true" aria-labelledby="pop-t" hidden>'
            '<div class="pop-box"><button class="pop-x" type="button" aria-label="Close">&times;</button>'
            '<div class="pop-img"><div class="pop-paper"><img src="/assets/img/sample-report.webp" alt="First page of the sample monthly reporting package" width="760" height="591" loading="lazy"></div></div>'
            '<div class="pop-body"><span class="pop-eye">Free sample</span>'
            '<h2 id="pop-t">See what your monthly owner report could look like</h2>'
            '<p>Download our sample monthly reporting package for a fictional property: commentary, income statement against budget, rent roll, receivables, bank reconciliation and close sign-off.</p>'
            '<div class="pop-btns"><a class="btn btn-green" href="/assets/samples/yourfinb-sample-reporting-package.pdf?v=2" target="_blank" rel="noopener" data-pop-go>Download the sample (PDF)</a>'
            '<a class="btn btn-on" href="%s" target="_blank" rel="noopener" data-pop-go>Book a consultation</a></div>'
            '<button class="pop-no" type="button">No thanks</button></div></div></div>') % CAL

WA_ICON = ('<svg viewBox="0 0 32 32" width="28" height="28" aria-hidden="true"><path fill="currentColor" d="M16 3C8.8 3 3 8.7 3 15.8c0 2.5.7 4.9 2 7L3 29l6.4-2c2 1.1 4.3 1.7 6.6 1.7 7.2 0 13-5.7 13-12.8S23.2 3 16 3zm0 23.4c-2.1 0-4.1-.6-5.9-1.6l-.4-.2-3.8 1.2 1.2-3.7-.3-.4c-1.2-1.8-1.8-3.8-1.8-5.9C5 9.9 10 5.1 16 5.1s11 4.8 11 10.7-5 10.6-11 10.6zm6-7.9c-.3-.2-2-1-2.3-1.1-.3-.1-.5-.2-.8.2-.2.3-.9 1.1-1.1 1.3-.2.2-.4.2-.7.1-.3-.2-1.4-.5-2.6-1.6-1-.9-1.6-1.9-1.8-2.2-.2-.3 0-.5.1-.7l.5-.6c.2-.2.2-.4.3-.6.1-.2 0-.4 0-.6l-1-2.5c-.3-.7-.6-.6-.8-.6h-.7c-.2 0-.6.1-.9.4-.3.3-1.2 1.1-1.2 2.8s1.2 3.2 1.4 3.5c.2.2 2.4 3.6 5.8 5 .8.3 1.4.5 1.9.7.8.3 1.5.2 2.1.1.6-.1 2-.8 2.3-1.6.3-.8.3-1.5.2-1.6-.1-.1-.3-.2-.6-.4z"/></svg>')
CHAT_TOPICS = ['What services do you offer?', 'Which software do you work in?', 'How does pricing work?',
               'How do we get started?', 'How do you protect our data?']
CHAT_ICON = ('<svg viewBox="0 0 24 24" width="22" height="22" aria-hidden="true"><path fill="currentColor" d="M4 4h16a2 2 0 0 1 2 2v10a2 2 0 0 1-2 2H9l-5 4v-4a2 2 0 0 1-2-2V6a2 2 0 0 1 2-2zm3 6.2a1.3 1.3 0 1 0 0 2.6 1.3 1.3 0 0 0 0-2.6zm5 0a1.3 1.3 0 1 0 0 2.6 1.3 1.3 0 0 0 0-2.6zm5 0a1.3 1.3 0 1 0 0 2.6 1.3 1.3 0 0 0 0-2.6z"/></svg>')

def chat():
    faq = ''.join('<button type="button" class="wa-opt" data-msg="%s"><span>%s</span><i aria-hidden="true">&rsaquo;</i></button>' % (x, x) for x in CHAT_TOPICS)
    arrow = '<i aria-hidden="true">&rarr;</i>'
    avs = ''.join('<img src="/assets/team/%s.webp?v=2" alt="" width="30" height="30">' % n for n in ('hritik-dang', 'jinita-panchmatiya', 'dattu-chauhan'))
    x = '<button type="button" class="wa-x" aria-label="Close chat">&times;</button>'
    return ('<div class="wa" id="wa">'
            '<div class="wa-panel hc" id="wa-panel" role="dialog" aria-label="YourFinB help" hidden>'
            # ---- Home view
            '<div class="hc-view hc-home" data-view="home">'
            '<div class="hc-top"><div class="hc-row"><img class="hc-logo" src="/assets/logo-white.svg" alt="YourFinB" width="110" height="34">'
            '<div class="hc-avs">' + avs + '</div>' + x + '</div>'
            '<h3>Hello 👋<br>How can we help?</h3><p>Real estate accounting answers, any time.</p></div>'
            '<div class="hc-cards">'
            '<button type="button" class="hc-card main" data-go="chat"><span><b>Ask a question</b><small>Instant answers from our team&rsquo;s guide</small></span>' + arrow + '</button>'
            '<a class="hc-card" href="' + CAL + '" target="_blank" rel="noopener"><span><b>Book a 30-minute call</b><small>Pick a time with our team</small></span>' + arrow + '</a>'
            '<a class="hc-card" href="mailto:' + EMAIL + '"><span><b>Email us</b><small>' + EMAIL + '</small></span>' + arrow + '</a></div>'
            '<form class="hc-search" id="hc-search"><input type="text" name="q" placeholder="Search: CAM, pricing, Yardi&hellip;" aria-label="Search our answers" autocomplete="off" maxlength="300">'
            '<button type="submit" aria-label="Search"><svg viewBox="0 0 24 24" width="17" height="17" aria-hidden="true"><path fill="none" stroke="currentColor" stroke-width="2.2" d="M10.5 18a7.5 7.5 0 1 1 0-15 7.5 7.5 0 0 1 0 15zM16 16l5 5"/></svg></button></form>'
            '<div class="hc-faq"><p class="wa-sub">Popular questions</p><div class="wa-opts">' + faq + '</div></div></div>'
            # ---- Chat view
            '<div class="hc-view hc-chat" data-view="chat" hidden>'
            '<div class="hc-chead"><button type="button" class="hc-back" data-go="home" aria-label="Back to home">&larr;</button>'
            '<img src="/assets/team/hritik-dang.webp?v=2" alt="" width="36" height="36"><div><b>YourFinB Assistant</b><span>Our team replies by email</span></div>' + x + '</div>'
            '<div class="wa-body" id="ai-log" aria-live="polite"><div class="wa-msg bot"><b>Hello! 👋 How can I help you today?</b>Ask me about our services, the software we work in, pricing or how to get started. For anything else, our team will reply by email.</div></div>'
            '<form class="ai-lead" id="ai-lead" hidden novalidate><p class="ai-lead-t">Leave your details and our team will email you</p>'
            '<input type="text" name="name" placeholder="Your name" aria-label="Your name" autocomplete="name" maxlength="100">'
            '<input type="email" name="email" placeholder="Work email (required)" aria-label="Work email" autocomplete="email" required maxlength="200">'
            '<input type="text" name="company" placeholder="Company (optional)" aria-label="Company" autocomplete="organization" maxlength="150">'
            '<input type="text" name="website" class="ai-hp" tabindex="-1" autocomplete="off" aria-hidden="true">'
            '<div class="ai-lead-row"><button type="submit" class="ai-send-lead">Send to the team</button><button type="button" class="ai-cancel">Not now</button></div>'
            '<p class="ai-err" hidden></p></form>'
            '<form class="wa-form" id="ai-form"><input type="text" name="m" placeholder="Type your question" aria-label="Your question" autocomplete="off" maxlength="1200">'
            '<button type="submit" aria-label="Send"><svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true"><path fill="currentColor" d="M3 20.5 21 12 3 3.5v6.6l12 1.9-12 1.9z"/></svg></button></form>'
            '<p class="wa-note"><button type="button" class="ai-person">Talk to a person</button></p></div>'
            # ---- Contact view
            '<div class="hc-view hc-contact" data-view="contact" hidden>'
            '<div class="hc-chead"><button type="button" class="hc-back" data-go="home" aria-label="Back to home">&larr;</button><div><b>Contact us</b><span>We reply within one business day</span></div>' + x + '</div>'
            '<div class="hc-clist">'
            '<a class="hc-card" href="mailto:' + EMAIL + '"><span><b>Email</b><small>' + EMAIL + '</small></span>' + arrow + '</a>'
            '<a class="hc-card" href="tel:' + PHONE_TEL + '"><span><b>Call or WhatsApp</b><small>' + PHONE + '</small></span>' + arrow + '</a>'
            '<a class="hc-card" href="' + CAL + '" target="_blank" rel="noopener"><span><b>Book a 30-minute call</b><small>Pick a time that suits you</small></span>' + arrow + '</a>'
            '<a class="hc-card" href="/contact/"><span><b>Contact page</b><small>Send us your portfolio details</small></span>' + arrow + '</a>'
            '<p class="hc-addr"><b>India office</b> Office 509, Empire Edge, Gotri - Vasna Rd, Vadodara, Gujarat 390007<br><b>Registered office (USA)</b> 30 N Gould St, Ste N, Sheridan, WY 82801</p></div></div>'
            # ---- Tabs
            '<nav class="hc-tabs" aria-label="Help sections"><button type="button" data-go="home" class="on">Home</button><button type="button" data-go="chat">Chat</button><button type="button" data-go="contact">Contact</button></nav>'
            '</div>'
            '<span class="wa-hint" id="wa-hint" hidden>Questions? Ask us here</span>'
            '<button type="button" class="wa-btn" id="wa-btn" aria-label="Open help" aria-expanded="false" aria-controls="wa-panel"><span class="wa-ic">%s</span><span class="wa-lb">Ask YourFinB</span></button></div>') % CHAT_ICON

# ---------- SEO: search-focused titles and descriptions ----------
SEO = {
 '/software/buildium/': ('Outsourced Buildium Accounting & Trust Reconciliation | YourFinB', None),
 '/software/rent-manager/': ('Outsourced Rent Manager Accounting Services | YourFinB', None),
 '/software/entrata/': ('Outsourced Entrata Accounting for Multifamily | YourFinB', None),
 '/software/realpage/': ('Outsourced RealPage Accounting for Multifamily | YourFinB', None),
 '/software/mri/': ('Outsourced MRI Software Accounting & CAM | YourFinB', None),
 '/software/propertyware/': ('Outsourced Propertyware Accounting Services | YourFinB', None),
 '/software/resman/': ('Outsourced ResMan Accounting for Multifamily | YourFinB', None),
 '/software/netsuite/': ('NetSuite Accounting for Real Estate Companies | YourFinB', None),
 '/software/zoho-books/': ('Zoho Books Accounting for Real Estate | YourFinB', None),
 '/case-studies/multi-entity-commercial-portfolio/': ('Case Study: Multi-Entity Commercial Portfolio | YourFinB', None),
 '/case-studies/property-accounting-and-cam/': ('Case Study: Property Accounting and CAM | YourFinB', None),
 '/case-studies/refinancing-support/': ('Case Study: Ten-Property Refinancing Support | YourFinB', None),
 '/insights/cre-financial-reporting-owners-lenders/': ('CRE Financial Reporting for Owners and Lenders | YourFinB', None),
 '/insights/multi-property-multi-entity-accounting/': ('Multi-Property, Multi-Entity Accounting Guide | YourFinB', None),
 '/insights/tenant-improvements-landlord-accounting/': ('Tenant Improvement Accounting for Landlords | YourFinB', None),
 '/industries/real-estate-developers/': ('Real Estate Developer Accounting Services | YourFinB', None),
 '/software/quickbooks/': ('QuickBooks Bookkeeping for Rental Properties | YourFinB', None),
 '/': ('Outsourced Real Estate Accounting Firm | YourFinB',
       'Outsourced real estate and property accounting for US owners, property managers and CPA firms. Yardi Breeze, AppFolio and QuickBooks bookkeeping, CAM reconciliation and month-end close by a CA-led team.'),
 '/solutions/': ('Real Estate Accounting Services | YourFinB', None),
 '/solutions/outsourced-property-accounting/': ('Outsourced Property Accounting Services | YourFinB',
       'Outsourced property accounting and bookkeeping for US real estate: bank and trust reconciliations, payables, tenant receivables, owner statements and month-end close inside Yardi, AppFolio or QuickBooks.'),
 '/solutions/cam-reconciliation/': ('CAM Reconciliation Services for Commercial Landlords | YourFinB',
       'Outsourced CAM reconciliation services: year-end CAM, real estate tax and insurance reconciliations prepared lease by lease with pro-rata shares, gross-ups, caps and tenant-ready statements.'),
 '/solutions/multi-entity-accounting/': ('Multi-Entity Real Estate Accounting | YourFinB', None),
 '/solutions/financial-controller-services/': ('Outsourced Controller Services for Real Estate | YourFinB', None),
 '/solutions/fractional-cfo-services/': ('Fractional CFO Services for Real Estate Companies | YourFinB', None),
 '/solutions/accounting-cleanup-and-migration/': ('Real Estate Catch-Up Bookkeeping & Cleanup | YourFinB', None),
 '/solutions/acquisition-accounting/': ('Property Acquisition Accounting | YourFinB', None),
 '/solutions/real-estate-financial-reporting/': ('Real Estate Financial Reporting Services | YourFinB', None),
 '/solutions/real-estate-financial-modeling/': ('Real Estate Financial Modeling Services | YourFinB', None),
 '/solutions/white-label-accounting/': ('White-Label Real Estate Accounting for CPA Firms | YourFinB',
       'White-label and outsourced real estate accounting for US CPA firms: property bookkeeping, CAM reconciliations and multi-entity close delivered under your brand with NDA and senior review.'),
 '/software/': ('Yardi, AppFolio & QuickBooks Accounting Experts | YourFinB', None),
 '/software/yardi/': ('Outsourced Yardi Breeze & Voyager Accounting | YourFinB',
       'Outsourced Yardi accountants for Yardi Breeze, Breeze Premier and Voyager: tenant ledgers, CAM, bank reconciliations, payables and month-end close for US property owners and managers.'),
 '/software/yardi/breeze-health-check/': ('Free Yardi Breeze Health Check for Property Accounting | YourFinB', None),
 '/software/appfolio/': ('Outsourced AppFolio Bookkeeping Services | YourFinB',
       'Outsourced AppFolio bookkeeping for property managers: trust account reconciliations, owner statements and distributions, payables, tenant ledgers and month-end close.'),
 '/software/xero/': ('Xero Bookkeeping for Real Estate & Rental Properties | YourFinB', None),
 '/software/sage-intacct/': ('Sage Intacct Accounting for Real Estate Companies | YourFinB', None),
 '/industries/': ('Real Estate Accounting by Industry | YourFinB', None),
 '/industries/commercial-real-estate/': ('Commercial Real Estate Accounting Services (CRE) | YourFinB', None),
 '/industries/property-management-companies/': ('Property Management Company Accounting | YourFinB', None),
 '/industries/residential-and-multifamily/': ('Multifamily & Residential Property Accounting Services | YourFinB', None),
 '/industries/real-estate-private-equity/': ('Real Estate Private Equity Accounting | YourFinB', None),
 '/industries/real-estate-lending/': ('Accounting for Real Estate Lenders | YourFinB', None),
 '/how-we-work/': ('Real Estate Accounting Pricing & How We Work | YourFinB', None),
 '/about/': ('About Us: CA-Led Real Estate Accounting Team | YourFinB', None),
 '/about/our-office/': ('Our Office: Inside the YourFinB Accounting Team | YourFinB', None),
 '/contact/': ('Contact Us: Book a Consultation | YourFinB', None),
}

# ---------- SEO: structured data (JSON-LD) ----------
def _txt(h):
    return html.unescape(re.sub(r'<[^>]+>', '', h)).replace('\xa0', ' ').strip()

ORG_LD = {
  '@type': ['ProfessionalService', 'AccountingService'], '@id': SITE + '/#org',
  'name': 'YourFinB', 'legalName': 'YourFinB LLC', 'url': SITE + '/',
  'logo': SITE + '/assets/logo.svg', 'image': SITE + '/assets/og.png',
  'email': EMAIL, 'telephone': PHONE_TEL,
  'description': 'Outsourced accounting for US real estate owners, property managers and CPA firms: property accounting, CAM reconciliation, multi-entity accounting, controller and fractional CFO services in Yardi, AppFolio, QuickBooks, Xero and Sage Intacct.',
  'founder': {'@type': 'Person', 'name': 'Hritik Dang', 'jobTitle': 'Founder, Chartered Accountant'},
  'address': [
    {'@type': 'PostalAddress', 'streetAddress': '30 N Gould St, Ste N', 'addressLocality': 'Sheridan', 'addressRegion': 'WY', 'postalCode': '82801', 'addressCountry': 'US'},
    {'@type': 'PostalAddress', 'streetAddress': 'Office 509, Empire Edge, Gotri - Vasna Rd, near Nilamber Circle, Saiyed Vasna', 'addressLocality': 'Vadodara', 'addressRegion': 'Gujarat', 'postalCode': '390007', 'addressCountry': 'IN'}],
  'areaServed': {'@type': 'Country', 'name': 'United States'},
  'knowsAbout': ['Real estate accounting', 'Property accounting', 'CAM reconciliation', 'Yardi Breeze', 'Yardi Voyager', 'AppFolio', 'QuickBooks Online', 'Xero', 'Sage Intacct', 'Multi-entity accounting', 'Trust accounting', 'Month-end close'],
  'serviceType': ['Outsourced property accounting', 'CAM reconciliation', 'Multi-entity accounting', 'Financial controller services', 'Fractional CFO services', 'White-label accounting for CPA firms', 'Accounting cleanup and migration'],
}

def jsonld(path, title, desc, body):
    g = [dict(ORG_LD), {'@type': 'WebSite', '@id': SITE + '/#site', 'url': SITE + '/', 'name': 'YourFinB', 'publisher': {'@id': SITE + '/#org'}}]
    if path != '/':
        g = [{'@type': ORG_LD['@type'], '@id': SITE + '/#org', 'name': 'YourFinB', 'url': SITE + '/'}]
    g.append({'@type': 'WebPage', '@id': SITE + path + '#page', 'url': SITE + path, 'name': title, 'description': desc,
              'isPartOf': {'@id': SITE + '/#site'}, 'about': {'@id': SITE + '/#org'}})
    m = re.search(r'<nav class="crumbs"[^>]*>(.*?)</nav>', body, re.S)
    if m:
        items = [(_txt(t), SITE + u) for u, t in re.findall(r'<a href="([^"]+)">(.*?)</a>', m.group(1))]
        last = re.search(r'aria-current="page"[^>]*>(.*?)</span>', m.group(1), re.S)
        if last: items.append((_txt(last.group(1)), SITE + path))
        g.append({'@type': 'BreadcrumbList', 'itemListElement': [
            {'@type': 'ListItem', 'position': i + 1, 'name': n, 'item': u} for i, (n, u) in enumerate(items)]})
    qs = re.findall(r'<details class="q"><summary>(.*?)</summary><div class="a">(.*?)</div></details>', body, re.S)
    if qs:
        g.append({'@type': 'FAQPage', '@id': SITE + path + '#faq', 'mainEntity': [
            {'@type': 'Question', 'name': _txt(q), 'acceptedAnswer': {'@type': 'Answer', 'text': _txt(a)}} for q, a in qs]})
    if path.startswith('/solutions/') and path != '/solutions/':
        g.append({'@type': 'Service', 'name': _txt(title.split(' | ')[0]), 'description': desc, 'url': SITE + path,
                  'provider': {'@id': SITE + '/#org'}, 'areaServed': {'@type': 'Country', 'name': 'United States'}})
    if path.startswith('/insights/') and path != '/insights/':
        g.append({'@type': 'Article', 'headline': _txt(title.split(' | ')[0])[:110], 'description': desc, 'mainEntityOfPage': SITE + path,
                  'author': {'@type': 'Person', 'name': 'Hritik Dang'}, 'publisher': {'@id': SITE + '/#org'}, 'image': SITE + '/assets/og.png'})
    return '<script type="application/ld+json">%s</script>' % json.dumps({'@context': 'https://schema.org', '@graph': g}, ensure_ascii=False).replace('</', '<\\/')

def render(p):
    path = p['path']
    title = p['title'] if path == '/' else p['title'] + ' | YourFinB'
    desc_raw = p['description']
    if path in SEO:
        title = SEO[path][0]
        if SEO[path][1]: desc_raw = SEO[path][1]
    desc = e(desc_raw)
    body = add_pic(path, highlight(path, p['body'])) + (CTA if p.get('cta', True) else '')
    head = ('<!doctype html><html lang="en"><head>' + GTM_HEAD + '<meta charset="utf-8"><meta name="google-site-verification" content="9NCrC-JitgNRkTfJF_i6uPr84G0ap4BgxnHvJCYwggk"><meta name="viewport" content="width=device-width, initial-scale=1">'
            '<title>%s</title><meta name="description" content="%s"><link rel="canonical" href="%s%s">'
            '<meta property="og:type" content="website"><meta property="og:title" content="%s"><meta property="og:description" content="%s">'
            '<meta property="og:url" content="%s%s"><meta property="og:image" content="%s/assets/og.png">'
            '<meta name="theme-color" content="#0a1b2f"><link rel="icon" href="/assets/favicon.png">'
            '<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
            '<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Source+Serif+4:opsz,wght@8..60,500;8..60,600&display=swap" rel="stylesheet">'
            '<link rel="stylesheet" href="/assets/styles.css?v=%s">'
            '<script>(function(){var d=document.documentElement;try{'
            'if(matchMedia("(prefers-reduced-motion: reduce)").matches||localStorage.getItem("yfb-seen")){d.classList.add("no-splash")}'
            'else{localStorage.setItem("yfb-seen","1");d.classList.add("has-splash")}}catch(e){d.classList.add("no-splash")}})()</script>'
            '</head><body>' + GTM_BODY + '<div class="splash" aria-hidden="true"><div class="splash-in"><span class="splash-logo">'
            '<img src="/assets/logo-white.svg?v=1" width="229" height="69" alt=""></span><span class="splash-bar"></span></div></div>') % (
        e(title), desc, SITE, path, e(title), desc, SITE, path, SITE, VER)
    head = head.replace('</head>', jsonld(path, title, desc_raw, body) + '</head>', 1)
    page_html = (head + header(p.get('nav', '')) + '<main id="main">' + body + '</main>' + footer() + ('' if p['path'] in NO_POPUP else popup()) + chat()
                 + '<script src="/assets/site.js?v=%s" defer></script></body></html>' % VER)
    out = os.path.join(ROOT, '404.html') if path == '/404/' else (
        os.path.join(ROOT, 'index.html') if path == '/' else os.path.join(ROOT, path.strip('/'), 'index.html'))
    os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out, 'w', encoding='utf-8').write(page_html)

# Old URLs from the previous site -> new pages (permanent redirects on Vercel)
REDIRECTS = {
    '/services/': '/solutions/',
    '/property-management-accounting/': '/industries/property-management-companies/',
    '/commercial-real-estate-accounting/': '/industries/commercial-real-estate/',
    '/cam-reconciliation/': '/solutions/cam-reconciliation/',
    '/outsourced-property-accountants/': '/solutions/outsourced-property-accounting/',
    '/why-outsource/': '/insights/when-to-outsource-property-accounting/',
    '/partners/': '/solutions/white-label-accounting/',
    '/software/yardi-breeze/': '/software/yardi/',
    '/software/yardi-voyager/': '/software/yardi/',
    '/software/buildium-rent-manager-quickbooks-xero/': '/software/quickbooks/',
    '/case-studies/portfolio-accounting/': '/case-studies/multi-entity-commercial-portfolio/',
    '/case-studies/multi-entity-controls/': '/case-studies/multi-entity-commercial-portfolio/',
    '/case-studies/financial-operations/': '/case-studies/multi-entity-commercial-portfolio/',
    '/case-studies/cam-reconciliation/': '/case-studies/property-accounting-and-cam/',
    '/case-studies/lease-accounting/': '/case-studies/property-accounting-and-cam/',
    '/clients/': '/',
    '/contact-us/': '/contact/',
    '/contactus/': '/contact/',
    '/about-us/': '/about/',
    '/aboutus/': '/about/',
    '/our-team/': '/about/',
    '/team/': '/about/',
    '/pricing/': '/how-we-work/',
    '/blog/': '/insights/',
    '/resources/': '/insights/',
    '/book/': '/contact/',
    '/book-a-consultation/': '/contact/',
    '/consultation/': '/contact/',
    '/home/': '/',
    '/yardi/': '/software/yardi/',
    '/yardi-breeze/': '/software/yardi/',
    '/appfolio/': '/software/appfolio/',
    '/services/cam-reconciliation/': '/solutions/cam-reconciliation/',
}
OLD_DIRS = ['services', 'property-management-accounting', 'commercial-real-estate-accounting', 'cam-reconciliation',
            'outsourced-property-accountants', 'why-outsource', 'partners', 'clients', 'software/yardi-breeze', 'software/yardi-voyager',
            'software/buildium-rent-manager-quickbooks-xero', 'case-studies/portfolio-accounting', 'case-studies/multi-entity-controls',
            'case-studies/financial-operations', 'case-studies/cam-reconciliation', 'case-studies/lease-accounting']

if __name__ == '__main__':
    shutil.copy(os.path.join(B, 'styles.css'), os.path.join(ROOT, 'assets', 'styles.css'))
    shutil.copy(os.path.join(B, 'site.js'), os.path.join(ROOT, 'assets', 'site.js'))
    for d in OLD_DIRS:
        shutil.rmtree(os.path.join(ROOT, d), ignore_errors=True)
    pages = []
    cdir = os.path.join(B, 'content')
    for f in sorted(os.listdir(cdir)):
        if f.endswith('.py') and not f.startswith('_'):
            pages += importlib.import_module('content.' + f[:-3]).PAGES
    paths = [p['path'] for p in pages]
    dup = {x for x in paths if paths.count(x) > 1}
    if dup: raise SystemExit('duplicate paths: %s' % dup)
    for p in pages: render(p)
    # internal link check
    import re
    known = set(paths) | {'/'}
    bad = set()
    for p in pages:
        for h in re.findall(r'href="(/[^"#?]*)', p['body']):
            if not h.startswith('/assets/') and h not in known: bad.add((p['path'], h))
    for x in sorted(bad): print('BROKEN LINK', x)
    urls = [p for p in paths if p != '/404/']
    open(os.path.join(ROOT, 'sitemap.xml'), 'w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">%s</urlset>\n'
        % ''.join('<url><loc>%s%s</loc></url>' % (SITE, u) for u in urls))
    open(os.path.join(ROOT, 'robots.txt'), 'w').write('User-agent: *\nAllow: /\nSitemap: %s/sitemap.xml\n' % SITE)
    json.dump({'redirects': [{'source': k.rstrip('/'), 'destination': v, 'permanent': True} for k, v in REDIRECTS.items()]
               + [{'source': k, 'destination': v, 'permanent': True} for k, v in REDIRECTS.items()],
               'functions': {'api/chat.js': {'includeFiles': 'api/_knowledge.md', 'maxDuration': 30}, 'api/lead.js': {'maxDuration': 15}}},
              open(os.path.join(ROOT, 'vercel.json'), 'w'), indent=1)
    print('built', len(pages), 'pages')
    if MISSING_HL: print('HIGHLIGHT NOT FOUND:', MISSING_HL)
