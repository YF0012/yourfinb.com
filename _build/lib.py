"""Shared constants and HTML components for the YourFinB site.

Content modules in _build/content/ import from here and define PAGES = [page(...), ...].
"""
import html as _h

CAL = 'https://cal.com/your-finb/30min'
WA = 'https://wa.me/19143862264?text=Hi%20YourFinB%2C%20I%27d%20like%20to%20book%20a%20consultation.'
EMAIL = 'info@yourfinb.com'
PHONE = '+1 914-386-2264'
PHONE_TEL = '+19143862264'
SITE = 'https://yourfinb.com'
REG_ADDR = '30 N Gould St, Ste N, Sheridan, WY 82801, USA'
IN_ADDR = 'Office 509, Empire Edge, Gotri - Vasna Rd, near Nilamber Circle, Saiyed Vasna, Vadodara, Gujarat 390007, India'

# ---------- URL map ----------
SOLUTIONS = [
    ('/solutions/outsourced-property-accounting/', 'Outsourced Property Accounting', 'Day-to-day accounting and month-end close for your portfolio.'),
    ('/solutions/multi-entity-accounting/', 'Multi-Entity Accounting', 'Entity-level books, intercompany and consolidated reporting.'),
    ('/solutions/financial-controller-services/', 'Financial Controller Services', 'Review, oversight, internal controls and the monthly close.'),
    ('/solutions/fractional-cfo-services/', 'Fractional CFO Services', 'Forecasting, budgeting, portfolio and investor reporting.'),
    ('/solutions/real-estate-financial-reporting/', 'Real Estate Financial Reporting', 'Property, portfolio, lender and investor reporting packages.'),
    ('/solutions/acquisition-accounting/', 'Acquisition Accounting and Onboarding', 'Opening balances, property onboarding and data migration.'),
    ('/solutions/real-estate-financial-modeling/', 'Real Estate Financial Modeling', 'Underwriting, DCF, development and return models.'),
    ('/solutions/accounting-cleanup-and-migration/', 'Accounting Cleanup and Migration', 'Catch-up, historical reconciliation and system migration.'),
    ('/solutions/white-label-accounting/', 'White-Label Accounting Services', 'Real estate accounting capacity for US CPA firms.'),
    ('/solutions/cam-reconciliation/', 'CAM Reconciliation', 'Year-end CAM, tax and insurance recoveries.'),
]
INDUSTRIES = [
    ('/industries/commercial-real-estate/', 'Commercial Real Estate', 'Office, retail, industrial and mixed-use portfolios.'),
    ('/industries/property-management-companies/', 'Property Management Companies', 'Trust accounting, owner statements and fees.'),
    ('/industries/real-estate-private-equity/', 'Real Estate Private Equity', 'Fund, SPV and investor reporting support.'),
    ('/industries/real-estate-developers/', 'Real Estate Developers', 'Project cost tracking, draws and capitalization.'),
    ('/industries/real-estate-lending/', 'Real Estate Lending', 'Loan servicing records, covenants and borrower reporting.'),
    ('/industries/residential-and-multifamily/', 'Residential and Multifamily', 'Rent, deposits, turnover and property-level close.'),
]
SOFTWARE = [
    ('/software/yardi/', 'Yardi Accounting', 'Yardi Breeze, Breeze Premier and Voyager.'),
    ('/software/appfolio/', 'AppFolio Accounting', 'Residential, commercial and association portfolios.'),
    ('/software/quickbooks/', 'QuickBooks Accounting', 'QuickBooks Online set up for property-level reporting.'),
    ('/software/xero/', 'Xero Accounting', 'Xero with tracking categories by property and entity.'),
    ('/software/sage-intacct/', 'Sage Intacct Accounting', 'Multi-entity real estate in Sage Intacct.'),
]
OTHER_SW = [
    ('/software/buildium/', 'Buildium Accounting', 'Trust accounting, owner statements and HOA books for residential managers.'),
    ('/software/rent-manager/', 'Rent Manager Accounting', 'Residential and commercial portfolios, including CAM and recurring charges.'),
    ('/software/entrata/', 'Entrata Accounting', 'Multifamily, student and affordable communities on one platform.'),
    ('/software/realpage/', 'RealPage Accounting', 'Multifamily accounting for OneSite and RealPage Accounting users.'),
    ('/software/mri/', 'MRI Software Accounting', 'Commercial and residential portfolios with recoveries and lease data.'),
    ('/software/propertyware/', 'Propertyware Accounting', 'Single-family rental portfolios with owner and property-level reporting.'),
    ('/software/resman/', 'ResMan Accounting', 'Multifamily and affordable housing communities.'),
    ('/software/netsuite/', 'NetSuite Accounting', 'Multi-subsidiary general ledger and consolidation for real estate groups.'),
    ('/software/zoho-books/', 'Zoho Books Accounting', 'Smaller portfolios with reporting tags by property and entity.'),
]
COMPANY = [
    ('/about/', 'About Us'), ('/how-we-work/', 'How We Work and Pricing'), ('/case-studies/', 'Case Studies'),
    ('/insights/', 'Insights'), ('/software/yardi/breeze-health-check/', 'Free Yardi Breeze Health Check'),
    ('/insights/sample-reporting-package/', 'Sample Reporting Package'),
    ('/insights/month-end-close-checklist/', 'Month-End Close Checklist'), ('/contact/', 'Contact'),
]
INSIGHTS = [
    ('/insights/how-cam-reconciliations-work/', 'How CAM reconciliations work in commercial real estate'),
    ('/insights/property-level-month-end-close/', 'How to structure a property-level month-end close'),
    ('/insights/common-yardi-accounting-mistakes/', 'Common Yardi accounting mistakes and how to prevent them'),
    ('/insights/when-to-outsource-property-accounting/', 'When to outsource property accounting'),
    ('/insights/multi-property-multi-entity-accounting/', 'How to manage accounting across multiple properties and entities'),
    ('/insights/cre-financial-reporting-owners-lenders/', 'Commercial real estate financial reporting: what owners and lenders expect'),
    ('/insights/tenant-improvements-landlord-accounting/', "Accounting for tenant improvements from the landlord's side"),
    ('/insights/yardi-breeze-bank-reconciliation/', 'Yardi Breeze bank reconciliation: a step-by-step guide'),
    ('/insights/appfolio-owner-statement-checklist/', 'AppFolio owner statement checklist: what to check before statements go out'),
]

def url(name):
    """Look up a path by its display title (solutions, industries, software, insights)."""
    for lst in (SOLUTIONS, INDUSTRIES, SOFTWARE, OTHER_SW):
        for h, t, _ in lst:
            if t == name: return h
    for h, t in INSIGHTS + COMPANY:
        if t == name: return h
    raise KeyError(name)

# ---------- case studies ----------
CASES = {
    'multi': dict(href='/case-studies/multi-entity-commercial-portfolio/', img='/assets/img/case-multi.webp?v=2',
                  eyebrow='Multi-entity commercial real estate', title='Multi-entity accounting for a multi-property commercial portfolio',
                  body='Property-level accounting, intercompany corrections, payables and monthly reporting for a 30&ndash;40 property portfolio across multiple legal entities in Yardi Breeze.'),
    'cam': dict(href='/case-studies/property-accounting-and-cam/', img='/assets/img/case-cam.webp?v=2',
                eyebrow='Property accounting and CAM', title='Centralized property accounting, lease billing and CAM reconciliations',
                body='Translating commercial lease terms into accurate recurring billing, and preparing CAM estimates and tenant recoveries.'),
    'refi': dict(href='/case-studies/refinancing-support/', img='/assets/img/case-refi.webp?v=2',
                 eyebrow='Real estate finance support', title='Accounting support for a ten-property commercial refinancing in Virginia',
                 body='Reviewing appraisal-related expenditure and classifying refinancing costs across ten properties.'),
}
CASE_NOTE = ("These case studies describe different parts of one ongoing engagement with a US commercial real estate group. "
             "Some of the work was delivered through our founder's accounting practice, H Dang and Company. The client is not named, "
             "and tenant names, transaction details and non-public financial information are withheld. Images are stock photographs, not client properties.")

def e(s):
    return _h.escape(s, quote=True)

# ---------- components ----------
def btn(label, href, kind='green'):
    ext = href.startswith('http')
    return '<a class="btn btn-%s" href="%s"%s>%s</a>' % (kind, href, ' target="_blank" rel="noopener"' if ext else '', label)

def std_btns(dark=True):
    return '<div class="btns">%s%s</div>' % (btn('Book a consultation', CAL, 'green'), btn('Send an enquiry', '/contact/', 'ow' if dark else 'on'))

def crumbs(items):
    out = []
    for i, it in enumerate(items):
        if i == len(items) - 1:
            out.append('<span aria-current="page" style="margin:0;opacity:1">%s</span>' % it[0])
        else:
            out.append('<a href="%s">%s</a><span>/</span>' % (it[1], it[0]))
    return '<nav class="crumbs" aria-label="Breadcrumb">%s</nav>' % ''.join(out)

def hero(crumb, h1, lead, facts=None, buttons=True, byline=None, extra=''):
    left = crumbs(crumb) + '<h1>%s</h1><p class="lead">%s</p>' % (h1, lead)
    if byline: left += '<p class="byline">%s</p>' % byline
    if buttons is True: left += std_btns()
    elif buttons: left += buttons
    left += extra
    if facts:
        f = ''.join('<div><small>%s</small><b>%s</b></div>' % x for x in facts)
        inner = '<div class="hero-grid"><div>%s</div><div class="facts">%s</div></div>' % (left, f)
    else:
        inner = left
    return '<section class="hero"><div class="wrap">%s</div></section>' % inner

def strip(bold, text, label, href):
    return ('<section class="strip"><div class="wrap"><p><strong>%s</strong> %s</p>%s</div></section>'
            % (bold, text, btn(label, href, 'on')))

def rg(items, sans=False, one=False):
    cls = 'rg' + (' sans' if sans else '') + (' one' if one else '')
    return '<div class="%s">%s</div>' % (cls, ''.join('<div><h3>%s</h3><p>%s</p></div>' % x for x in items))

def problems(items, h2='Problems we are usually asked to fix', intro=None, bg=''):
    i = '<p class="intro">%s</p>' % intro if intro else ''
    return '<section class="sec %s"><div class="wrap"><h2>%s</h2>%s%s</div></section>' % (bg, h2, i, rg(items))

def tech(items, h2='Technical areas we cover', bg=''):
    return '<section class="sec %s"><div class="wrap"><h2>%s</h2>%s</div></section>' % (bg, h2, rg(items, sans=True))

def expect(items, h2='What you can expect'):
    return tech(items, h2, 'bg-grey')

def dash(items, top=False):
    return '<ul class="dash%s">%s</ul>' % (' top' if top else '', ''.join('<li>%s</li>' % x for x in items))

def included(groups, h2='What is included', intro='Scope is agreed in writing before we start. You decide which responsibilities stay with your team.'):
    g = ''.join('<div><h3>%s</h3>%s</div>' % (t, dash(items)) for t, items in groups)
    return '<section class="sec bg-beige"><div class="wrap"><h2>%s</h2><p class="intro">%s</p><div class="groups">%s</div></div></section>' % (h2, intro, g)

def steps(items, light=False, g2=False):
    cls = 'steps' + (' light' if light else '') + (' g2' if g2 else '')
    return '<ol class="%s">%s</ol>' % (cls, ''.join('<li><em>%d</em><b>%s</b><p>%s</p></li>' % (n, t, d) for n, (t, d) in enumerate(items, 1)))

ENGAGE_STEPS = [
    ('Introductory call', '30 minutes on your portfolio, entities, systems and what is not working.'),
    ('Review and proposal', 'We look at your ledgers and reconciliations, then send a written scope and fee.'),
    ('Handover', 'We document your procedures and run the first close alongside your team.'),
    ('Monthly close', 'A fixed close calendar, reviewed reports and a regular call with you.'),
]

def sw_start(sw_text, step_items, sw_link=('Software expertise', '/software/')):
    sw = '<h2>Software</h2>' + ('<p>%s</p>' % sw_text if sw_text else '') + '<a class="lnk" href="%s">%s &rarr;</a>' % (sw_link[1], sw_link[0])
    return ('<section class="sec"><div class="wrap two side"><div>%s</div><div><h2>Getting started</h2>%s</div></div></section>'
            % (sw, steps(step_items, light=True, g2=True)))

def case_card(key):
    c = CASES[key]
    return ('<article class="card"><div class="ci"><img src="%s" alt="" width="1000" height="667" loading="lazy"></div><div class="cb">'
            '<span class="eyebrow">%s</span><h3>%s</h3><p>%s</p><a class="lnk" href="%s">Read case study &rarr;</a></div></article>'
            % (c['img'], c['eyebrow'], c['title'], c['body'], c['href']))

def related_exp(text, key):
    return ('<section class="sec bg-beige"><div class="wrap two"><div><h2>Related experience</h2><p>%s</p>'
            '<a class="lnk" href="%s">Read the case study &rarr;</a><p class="note">Anonymized. Client details withheld.</p></div>%s</div></section>'
            % (text, CASES[key]['href'], case_card(key)))

def faq(items, h2='Common questions', sub=True):
    s = '<p>Not answered here? <a class="ul" href="/contact/">Ask us directly</a>.</p>' if sub else ''
    q = ''.join('<details class="q"><summary>%s</summary><div class="a"><p>%s</p></div></details>' % x for x in items)
    return '<section class="sec"><div class="wrap two side"><div><h2>%s</h2>%s</div><div class="faq">%s</div></div></section>' % (h2, s, q)

def related(items, h3='Related services and guides'):
    li = ''.join('<li><a href="%s">%s &rarr;</a></li>' % (href, t) for t, href in items)
    return '<section class="sec tight" style="padding-top:0"><div class="wrap rel"><h3>%s</h3><ul class="links">%s</ul></div></section>' % (h3, li)

def rel(*names):
    """Related links by display title."""
    return related([(n, url(n)) for n in names])

def sec(inner, bg='', cls=''):
    return '<section class="sec %s %s"><div class="wrap">%s</div></section>' % (bg, cls, inner)

def page(path, title, description, nav, body, cta=True):
    return dict(path=path, title=title, description=description, nav=nav, body=body, cta=cta)

# ---------- standard detail page (solution / industry / software) ----------
def detail(path, title, description, nav, crumb, h1, lead, facts, strip_, probs, incl, steps_=None, sw_text=None,
           exp=None, techs=None, rel_exp=None, faqs=None, rels=None, incl_intro=None, sw_link=('Software expertise', '/software/')):
    b = hero(crumb, h1, lead, facts)
    if strip_: b += strip(*strip_)
    if probs: b += problems(probs)
    if techs: b += tech(techs)
    if incl: b += included(incl, intro=incl_intro) if incl_intro else included(incl)
    if exp: b += expect(exp)
    b += sw_start(sw_text, steps_ or ENGAGE_STEPS, sw_link)
    if rel_exp: b += related_exp(*rel_exp)
    if faqs: b += faq(faqs)
    if rels: b += rel(*rels)
    return page(path, title, description, nav, b)

SAMPLE_REPORT = ('See the output:', 'a sample monthly reporting package with commentary, budget variance, rent roll and receivables.', 'View the sample', '/insights/sample-reporting-package/')
SAMPLE_CAM = ('See the output:', 'a sample tenant CAM reconciliation with exclusions, cap test and admin fee.', 'View the sample', '/insights/sample-cam-reconciliation/')
HEALTH = ('Free for Yardi Breeze users:', 'a 30-minute health check of your database with a property accountant. No login needed.', 'Get the free health check', '/software/yardi/breeze-health-check/')
