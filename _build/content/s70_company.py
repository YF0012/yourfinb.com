from lib import *

# ---------- About ----------
TEAM = [('Dattu Chauhan', 'Manager', "MBA (Finance) &middot; 4 years' experience", 'dattu-chauhan'),
        ('Jinita Panchmatiya', 'Senior Account Manager', "M.Com (Finance), MBA (Finance) &middot; 3 years' experience", 'jinita-panchmatiya'),
        ('Nachiket Bhagwat', 'Account Manager', "B.Com, M.Com &middot; 2 years' experience", 'nachiket-bhagwat'),
        ('Hemang Bhatt', 'International Business Development', "MCA &middot; 3 years' experience", 'hemang-bhatt')]

about = hero([('Home', '/'), ('About Us', '')], 'A real estate finance team led by a Chartered Accountant',
             'YourFinB gives US real estate companies an experienced accounting and finance team, with structured processes and senior oversight, working inside their existing systems.')
about += sec('<div class="two founder">'
             '<div class="mono"><img src="/assets/team/hritik-dang.webp?v=2" alt="CA Hritik Dang, Founder" width="640" height="800"></div>'
             '<div><h2>Hritik Dang, Chartered Accountant</h2>'
             '<p>Hritik is a Chartered Accountant (Institute of Chartered Accountants of India) and the founder of YourFinB. His experience spans international accounting, real estate finance, financial modeling and FP&amp;A.</p>'
             '<p>He also leads <strong>H Dang and Company</strong>, an established accounting and advisory firm that supports international clients with outsourced accounting, reporting and advisory work. YourFinB draws on that team&rsquo;s more than five years of experience and serves US real estate companies specifically.</p>'
             '<p>Hritik oversees every YourFinB engagement personally: he agrees scope with clients, sets the review standards and is available to client leadership directly.</p>'
             '<p class="muted">Hritik is not a US CPA, and YourFinB is not a licensed US CPA firm. We do not provide audit, review or other attest services, and we work alongside your CPA for tax and assurance.</p></div></div>')
about += sec('<h2>How we are set up, stated plainly</h2><div class="cards">%s</div>' % ''.join(
    '<div class="card scard"><h3>%s</h3><p style="margin:0">%s</p></div>' % x for x in [
        ('US entity', 'YourFinB LLC is a Wyoming limited liability company. Our Sheridan, Wyoming address is a registered address, not a staffed office. Contracts and invoicing are with the US entity.'),
        ('Delivery team', 'Our accountants work from our own office at %s, on company-managed devices, with working hours that overlap the US business day for calls and approvals.' % IN_ADDR),
        ('Professional oversight', 'Each engagement has a named preparer and a separate reviewer, with founder-level oversight. You always know who is doing the work and who checked it.')]), 'bg-beige')
about += sec('<h2>The people on your account</h2><div class="team4">%s</div>' % ''.join(
    '<div class="person"><div class="pi"><img src="/assets/team/%s.webp?v=5" alt="%s, %s" width="640" height="800" loading="lazy"></div><div class="pt"><h3>%s</h3><p class="r">%s</p><p>%s</p></div></div>'
    % (img, n, r, n, r, q) for n, r, q, img in TEAM))
about += sec('<div class="two side"><h2>Real estate, and only the work we do well</h2><div>%s<p style="margin-top:20px"><a class="lnk" href="/about/our-office/">See inside our office &rarr;</a> &nbsp; <a class="lnk" href="/data-protection/">How we protect client data &rarr;</a></p></div></div>'
             % dash(['We work with US real estate owners, operators, property managers, developers, lenders and the CPA firms that serve them.',
                     'We work in your systems: Yardi Breeze, Yardi Voyager, AppFolio, QuickBooks Online, Xero, Sage Intacct and others.',
                     'We describe our experience accurately: anonymized case studies, no invented statistics or testimonials.',
                     'We put scope, responsibilities and fees in writing before any work starts.'], top=True), 'bg-grey')

# ---------- How we work and pricing ----------
PLANS = [('Property Accounting', 'Proposal', 'monthly fee based on portfolio and scope',
          ['Tenant accounting and AP/AR', 'Bank and deposit reconciliations', 'Month-end close and property statements', 'Preparer and reviewer on every close']),
         ('Dedicated Finance Team', 'Custom', 'based on portfolio size, entities and complexity',
          ['Named accountants for your portfolio', 'Multi-entity and intercompany', 'CAM and recoveries', 'Reporting packages']),
         ('Controller and CFO Support', 'Custom', 'based on responsibilities and reporting',
          ['Close ownership and review', 'Controls and policies', 'Forecasting and budgets', 'Lender and investor reporting support']),
         ('Enterprise and Multi-Entity', 'Proposal', 'after a consultation and review',
          ['Large or complex portfolios', 'Several platforms or funds', 'Transitions and acquisitions', 'Combined accounting and oversight'])]
pr = hero([('Home', '/'), ('How We Work and Pricing', '')], 'Scope-based engagements for recurring real estate accounting',
          'We price on the work your portfolio actually requires, agree it in writing, and deliver on a fixed monthly calendar.')
pr += sec('<h2>Clear starting points, scoped to your portfolio</h2><div class="plans" style="margin-top:28px">%s</div>'
          '<div class="proj"><h3>Projects</h3><p>CAM reconciliations, cleanups, migrations, acquisition onboarding and financial models are quoted at a fixed fee after a short review of your leases, ledgers or data. Many clients start with a project before a monthly engagement.</p>'
          '<a class="lnk" href="/insights/sample-cam-reconciliation/">See a sample CAM reconciliation &rarr;</a></div>'
          '<p class="small muted" style="margin-top:18px">We don&rsquo;t publish fixed prices because no two portfolios need the same work. Every engagement is quoted in a written proposal after the consultation and system review.</p>'
          % ''.join('<div><h3>%s</h3><span class="pw">%s</span><span class="pc">%s</span>%s</div>' % (t, w, c, dash(i, top=True)) for t, w, c, i in PLANS))
pr += sec('<div class="two side"><h2>What determines the fee</h2><div class="two" style="gap:32px">%s%s</div></div>' % (
    dash(['Number of properties', 'Number of legal entities and bank accounts', 'Tenant count and lease complexity', 'Accounting software', 'Transaction volume'], top=True),
    dash(['Reporting requirements and deadlines', 'Overall portfolio complexity, including CAM and intercompany', 'Required staffing and seniority'], top=True)), 'bg-beige')
pr += '<section class="sec bg-navy"><div class="wrap"><h2>From first call to monthly rhythm</h2>%s</div></section>' % steps(ENGAGE_STEPS)
pr += sec('<div class="two side"><h2>What we do, and what stays with you</h2><div class="cards c2">%s</div></div>' % ''.join(
    '<div class="card scard"><h3>%s</h3>%s</div>' % (t, dash(i, top=True)) for t, i in [
        ('YourFinB', ['Transaction processing and coding', 'Reconciliations and close', 'Reporting packages and commentary', 'Documented procedures', 'Review before release']),
        ('Your team', ['Approving and releasing payments', 'Owning bank accounts and system access', 'Tenant, owner and vendor relationships', 'Final sign-off on reports', 'Tax filings and audits with your CPA'])]))
pr += sec('<h2>How we stay in touch</h2><div class="cards">%s</div>' % ''.join(
    '<div class="card scard"><h3>%s</h3><p style="margin:0">%s</p></div>' % x for x in [
        ('Weekly', 'Open-items list and questions, shared in one place.'),
        ('Monthly', 'Reporting package on an agreed date, followed by a review call.'),
        ('Always', 'Direct email access to your account lead and to our founder.')]), 'bg-grey')
pr += faq([("Why don't you publish a single price?", 'Two portfolios with the same number of properties can need very different work: entities, bank accounts, tenants, lease terms and reporting deadlines all change the effort. We review your setup first and then commit to a fixed fee in writing.'),
           ('Is there a minimum term?', 'The notice period for monthly work is set out in the written proposal before we start, so you know the commitment up front. Projects run to their agreed scope.'),
           ('Do you offer a trial?', 'You can start with a fixed-fee project, such as a reconciliation catch-up or a CAM reconciliation, before committing to monthly work. Yardi Breeze users can also book our free 30-minute health check.')])

# ---------- Contact ----------
def sel(name, opts, req=False):
    return '<select name="%s" id="f-%s"%s><option value="">Select</option>%s</select>' % (name, name.lower().replace(' ', '-'), ' required' if req else '', ''.join('<option>%s</option>' % o for o in opts))

def fld(label, inner, opt=False):
    lid = 'f-' + label.lower().replace(' ', '-').replace('(', '').replace(')', '')
    return '<div><label for="%s">%s%s</label>%s</div>' % (lid, label, ' <span>(optional)</span>' if opt else '', inner)

SERV = ['Property accounting', 'Multi-entity accounting', 'CAM reconciliation', 'Controller services', 'Fractional CFO', 'Financial reporting',
        'Acquisition accounting', 'Financial modeling', 'Cleanup or migration', 'White-label (CPA firm)']
form = ('<form class="form" id="enquiry"><h2 style="font-size:28px">Request a consultation</h2><p class="small muted">Only your name, work email and number of properties are required. Everything else is optional.</p><div class="fgrid">'
        + fld('Name', '<input type="text" id="f-name" name="Name" autocomplete="name" required>')
        + fld('Company name', '<input type="text" id="f-company-name" name="Company name" autocomplete="organization">', opt=True)
        + fld('Work email', '<input type="email" id="f-work-email" name="Work email" autocomplete="email" required>')
        + '<div><label for="f-website">Website <span>(optional)</span></label><input type="url" id="f-website" name="Website" placeholder="https://"></div>'
        + '<div><label for="f-number-of-properties">Number of properties</label>%s</div>' % sel('Number of properties', req=True, opts= ['1-5', '6-20', '21-50', '51-150', 'More than 150'])
        + '<div><label for="f-number-of-entities">Number of entities <span>(optional)</span></label>%s</div>' % sel('Number of entities', ['1', '2-5', '6-20', 'More than 20'])
        + '<div><label for="f-accounting-software">Accounting software <span>(optional)</span></label>%s</div>' % sel('Accounting software', ['Yardi Breeze', 'Yardi Voyager', 'AppFolio', 'QuickBooks Online', 'Xero', 'Sage Intacct', 'Buildium', 'Rent Manager', 'Entrata', 'RealPage', 'MRI Software', 'Propertyware', 'ResMan', 'NetSuite', 'Zoho Books', 'Other', 'Not sure yet'])
        + '<div><label for="f-expected-timeline">Expected timeline <span>(optional)</span></label>%s</div>' % sel('Expected timeline', ['As soon as possible', 'Within 1-3 months', 'Within 3-6 months', 'Just exploring'])
        + '</div><fieldset class="fs" style="border:0;padding:0;margin:20px 0 0"><legend style="font-size:14px;font-weight:600;color:var(--ink);margin-bottom:8px;padding:0">Services you need <span style="font-weight:400;color:var(--muted)">(optional)</span></legend><div class="checks">%s</div></fieldset>'
        % ''.join('<label><input type="checkbox" name="services" value="%s"> %s</label>' % (s, s) for s in SERV)
        + '<div class="fs"><label for="f-challenges">Current accounting challenges <span>(optional)</span></label><textarea id="f-challenges" name="Current accounting challenges" placeholder="For example: close takes six weeks, CAM not reconciled for 2025, moving to Yardi."></textarea></div>'
        + '<p class="small muted" style="margin-top:16px">Please do not send financial statements, bank details, tenant data or other confidential documents through this form. If needed, we will set up a secure channel after our first conversation. See our <a class="ul" href="/privacy-policy/">Privacy Policy</a>.</p>'
        + '<button class="btn btn-navy" type="submit">Request consultation</button>'
        + '<p id="sent" class="small" hidden style="margin-top:14px;color:var(--green)">Your email app should open with your request filled in. Press send there, or email us directly at %s.</p></form>' % EMAIL)
side = ('<aside class="side"><div class="sc top"><h3>Prefer to pick a time?</h3><p>Book a 30-minute call directly in our calendar.</p>%s</div>'
        '<div class="sc"><h3>Other ways to reach us</h3><p style="color:var(--ink);line-height:2"><a class="ul" href="mailto:%s">%s</a><br><a class="ul" href="tel:%s">%s</a><br>'
        '<a class="ul" href="%s" target="_blank" rel="noopener">WhatsApp</a></p>'
        '<div class="addrs"><div class="addr"><small>Registered office &middot; USA</small>YourFinB LLC<br>%s<br><em>A registered address, not a staffed office.</em></div>'
        '<div class="addr"><small>India office &middot; where our team works</small>%s</div></div></div>%s</aside>'
        % (btn('Book a consultation', CAL, 'navy'), EMAIL, EMAIL, PHONE_TEL, PHONE, WA, REG_ADDR, IN_ADDR,
           dash(['A reply within one business day', "Discussed in confidence; we're happy to sign an NDA before detailed conversations", 'No obligation'], top=True)))
ct = hero([('Home', '/'), ('Contact', '')], 'Book a confidential consultation',
          "Tell us about your portfolio, entities and systems. We'll come back with an honest view of how we could help and what it would cost.", buttons=False)
ct += '<section class="sec bg-grey"><div class="wrap art ct">%s%s</div></section>' % (form, side)


# ---------- Our Office ----------
GALLERY = [
    ('office-cabin', 'The founder&rsquo;s cabin', 'Where CA Hritik Dang reviews engagements, agrees scope with clients and joins calls with client leadership.', 'wide'),
    ('office-team-workspace', 'The accounting team&rsquo;s workspace', 'Our accountants work side by side here, so every close has a preparer and a reviewer in the same room.', 'tall'),
    ('office-cabin-desk', 'Video calls with clients', 'A quiet, wood-panelled room with a large screen for walkthroughs, month-end reviews and onboarding calls.', ''),
    ('office-terrace', 'The terrace garden', 'An open-air space for breaks and informal team discussions after a long close.', 'wide'),
]
office = hero([('Home', '/'), ('About Us', '/about/'), ('Our Office', '')], 'Inside our Vadodara office',
              'Your books are prepared and reviewed by our own team, working together from our office in Vadodara, India, not by freelancers working from home.')
office += sec('<div class="two side"><h2>A real office, a real team</h2><div>%s</div></div>' % dash([
    'Our accountants work together from Office 509, Empire Edge, in Vadodara, Gujarat.',
    'Work is done on company-managed devices, with working hours that overlap the US business day for calls and approvals.',
    'Each engagement has a named preparer and a separate reviewer, with oversight from our founder, CA Hritik Dang.'], top=True))
office += sec('<p class="eyebrow">Photo gallery</p><h2>Take a look around</h2><p class="muted og-tip">Click any photo to see it larger.</p><div class="og">%s</div>' % ''.join(
    '<figure class="og-i rv %s" style="--d:%dms"><button type="button" class="og-b" data-full="/assets/img/%s.webp" data-cap="%s" aria-label="View larger: %s">'
    '<img src="/assets/img/%s-sm.webp" srcset="/assets/img/%s-sm.webp 800w, /assets/img/%s.webp 1600w" sizes="(max-width:700px) 100vw, 50vw" alt="%s" width="800" height="600" loading="lazy" decoding="async"></button>'
    '<figcaption><b>%s</b><span>%s</span></figcaption></figure>'
    % (c, k * 90, img, t, t, img, img, img, t, t, d) for k, (img, t, d, c) in enumerate(GALLERY))
    + '<div class="og-lb" id="og-lb" hidden role="dialog" aria-modal="true" aria-label="Office photo"><button type="button" class="og-x" aria-label="Close">&times;</button>'
      '<button type="button" class="og-nav og-prev" aria-label="Previous photo">&larr;</button><figure><img alt=""><figcaption></figcaption></figure>'
      '<button type="button" class="og-nav og-next" aria-label="Next photo">&rarr;</button></div>', 'bg-beige')
XMAS = [('xmas-tree', 'Our Christmas tree', 'Decorated by the team in the founder&rsquo;s cabin.'),
        ('xmas-door', 'Merry Christmas at the door', 'Stars, stockings and tinsel to welcome everyone in.'),
        ('xmas-decor', 'Festive touches', 'Tinsel and greenery along the cabin sideboard.')]
office += sec('<div class="xm"><div class="xm-snow" aria-hidden="true">%s</div>'
              '<p class="eyebrow">Life at YourFinB</p><h2>Celebrating Christmas <span class="xm-star" aria-hidden="true">&#9733;</span></h2>'
              '<p class="xm-lead">Our clients are in the US, so Christmas matters to us too. This December the team decorated the office together, from the tree in the founder&rsquo;s cabin to the front door. Merry Christmas and happy holidays from all of us at YourFinB.</p>'
              '<div class="og xm-g">%s</div></div>' % (
    ''.join('<i style="--x:%d%%;--t:%ds;--s:%dpx;--w:%ds"></i>' % (x, t, sz, w) for x, t, sz, w in
            [(4,0,6,11),(13,4,4,14),(22,2,7,12),(31,7,5,15),(40,1,4,13),(49,5,6,11),(58,3,5,16),(67,8,7,12),(76,2,4,14),(85,6,6,13),(94,4,5,15)]),
    ''.join('<figure class="og-i rv" style="--d:%dms"><button type="button" class="og-b" data-full="/assets/img/%s.webp" data-cap="%s" aria-label="View larger: %s">'
            '<img src="/assets/img/%s-sm.webp" alt="%s" width="700" height="933" loading="lazy" decoding="async"></button>'
            '<figcaption><b>%s</b><span>%s</span></figcaption></figure>' % (k * 110, img, t, t, img, t, t, d) for k, (img, t, d) in enumerate(XMAS))), 'xm-sec')
office += sec('<div class="og-visit"><div><p class="eyebrow">Visit us</p><h2>Our India office</h2><p>%s</p>'
              '<p class="muted">Visits are by appointment. Our registered office in the USA is in Sheridan, Wyoming; it is a registered address, not a staffed office.</p></div>'
              '<div class="og-acts">%s<a class="lnk" href="https://www.google.com/maps/search/?api=1&amp;query=Empire+Edge+Gotri+Vasna+Road+Vadodara" target="_blank" rel="noopener">Open in Google Maps &rarr;</a>'
              '<a class="lnk" href="/about/">Meet the team &rarr;</a></div></div>' % (IN_ADDR, btn('Book a consultation', CAL)))

PAGES = [
    page('/about/', 'About YourFinB', 'A real estate finance team led by Chartered Accountant Hritik Dang, working inside your systems with a preparer and reviewer on every close.', 'about', about),
    page('/about/our-office/', 'Our Office', 'Photos of the YourFinB office in Vadodara, India, where our accountants prepare and review client books on company-managed devices.', 'about', office),
    page('/how-we-work/', 'How we work and pricing', 'Scope-based engagements for recurring real estate accounting: what determines the fee, how we start and what stays with your team.', 'about', pr),
    page('/contact/', 'Contact', 'Book a confidential consultation with YourFinB. Tell us about your portfolio, entities and systems; we reply within one business day.', 'contact', ct, cta=False),
]
