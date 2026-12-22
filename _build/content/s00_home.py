from lib import *

PROBS = [
    ('Delayed month-end close', 'Reports land weeks after month-end, so decisions are made on old numbers.'),
    ('Inaccurate property-level statements', 'Coding errors and missing accruals distort property results.'),
    ('Complex CAM reconciliations', 'Lease-by-lease recovery terms that are late, wrong or never billed.'),
    ('Unreconciled tenant ledgers', 'Unapplied cash, old credits and balances nobody can explain.'),
    ('Multiple entities and bank accounts', 'Dozens of LLCs and accounts with intercompany balances that drift.'),
    ('Limited visibility into cash flow', 'No reliable view of cash across properties and entities.'),
    ('Hard to hire property accountants', 'Experienced real estate accountants are scarce and slow to replace.'),
    ('Inconsistent accounting across properties', 'Each property follows its own habits, so the portfolio view breaks.'),
    ('Acquisition-related accounting', 'New properties arrive with messy opening balances and tenant data.'),
]
ROWS = [
    ('Property Accounting', '/solutions/outsourced-property-accounting/', 'Day-to-day accounting for each property, from tenant ledgers and payables to bank reconciliations and the month-end close.',
     'Tenant accounting, Rent schedules, Accounts payable and receivable, Bank reconciliations'),
    ('Multi-Entity Accounting', '/solutions/multi-entity-accounting/', 'Clean books for every LLC, intercompany balances that agree, and one consolidated view.',
     'Entity-level financial statements, Intercompany reconciliations, Consolidated reporting, Centralized accounting processes'),
    ('Financial Controller Services', '/solutions/financial-controller-services/', "Senior review of your team's close, practical internal controls and budget variance analysis.",
     'Review and oversight of accounting, Monthly financial close, Internal controls, Budget versus actual analysis'),
    ('Fractional CFO Services', '/solutions/fractional-cfo-services/', 'Cash forecasts, budgets, portfolio reporting and support for lender and investor requests.',
     'Cash flow forecasting, Budgeting and financial planning, Portfolio performance reporting, Lender and investor reporting support'),
    ('Acquisition Accounting', '/solutions/acquisition-accounting/', 'Closing entries, opening balances and tenant data set up correctly when you buy a property.',
     'Opening balance setup, Property onboarding, Chart of accounts mapping, Lease and tenant data migration'),
    ('Real Estate Financial Modeling', '/solutions/real-estate-financial-modeling/', 'Underwriting, DCF, development and return models with transparent assumptions.',
     'Acquisition underwriting, DCF valuations, Development feasibility models, Debt schedules'),
]
WHY = [
    ('We only do real estate', "Tenant ledgers, recoveries, intercompany and lender reporting are our daily work. We don't take on general small-business bookkeeping."),
    ('Two people on every close', 'One accountant prepares, a second reviews, and Hritik oversees the engagement. Nothing reaches you unchecked.'),
    ('You talk to the people doing the work', 'No sales layer in between. You email your accountant and Hritik directly.'),
    ('Your system, your data', 'We work in your Yardi, AppFolio or QuickBooks under named logins you control and can switch off at any time.'),
]

b = ('<section class="hhero"><div class="hhero-t"><h1>Accounting for US real estate owners and property managers</h1>'
     '<p>Property accounting, multi-entity books and controller support, done inside your Yardi, AppFolio or QuickBooks by a CA-led team that works only on real estate.</p>'
     '<div class="btns">%s%s</div>'
     '<a class="hproof" href="/case-studies/multi-entity-commercial-portfolio/"><b>Current work:</b> accounting for a 30&ndash;40 property US commercial portfolio in Yardi Breeze <span aria-hidden="true">&rarr;</span></a></div>'
     '<div class="hhero-i"><img src="/assets/img/hero-home-pillar.webp" alt="Looking up at a modern office building with a concrete pillar and lit windows" width="1002" height="958" fetchpriority="high"></div></section>') % (
    btn('Book a consultation', CAL), btn('See what we do', '/solutions/', 'ow'))

b += sec('<div class="two"><p class="lead-serif">We run property accounting, CAM and multi-entity reporting for US real estate portfolios of any size, from a handful of buildings to large multi-entity groups.</p>'
         '<div><p>YourFinB is led by Hritik Dang, a Chartered Accountant. Our team brings more than five years of experience in outsourced accounting for international clients, working from our own office in India. Our working hours overlap the US working day.</p>'
         '<p>We work only in real estate, and every close is prepared by one accountant and reviewed by another before it reaches you.</p>'
         '<a class="lnk" href="/about/">About the team &rarr;</a></div></div>')

b += sec('<h2>Recent work</h2><p class="intro">Anonymized examples from our engagement with a US commercial real estate group. We describe what we did, not invented savings figures.</p>'
         '<div class="cards">%s%s%s</div><p class="note">%s</p>' % (case_card('multi'), case_card('cam'), case_card('refi'), CASE_NOTE))

b += problems(PROBS, 'More properties usually means messier books',
              'Each new property brings tenants, leases, bank accounts and often another LLC. These are the problems we are usually called in to fix.', 'bg-beige')

rows = ''.join('<div><h3><a href="%s" style="text-decoration:none">%s</a></h3><p>%s</p><p class="f">%s</p></div>' % (h, t, d, f) for t, h, d, f in ROWS)
b += sec('<h2>What we do</h2><p class="intro">Most clients start with property accounting and add controller or CFO support later.</p><div class="rows">%s</div>'
         '<p style="margin-top:24px">We also handle <a class="ul" href="/solutions/cam-reconciliation/">CAM reconciliations</a>, '
         '<a class="ul" href="/solutions/accounting-cleanup-and-migration/">cleanups and system migrations</a>, and '
         '<a class="ul" href="/solutions/white-label-accounting/">white-label work for US CPA firms</a>.</p>' % rows)

b += sec('<div class="callout"><div><h2>Using Yardi Breeze?</h2><p style="margin:0">Book a free 30-minute health check. You share your screen, we go through tenant ledgers, bank reconciliations, deposits and CAM estimates with you, and afterwards we email a short list of what we found. No login needed.</p></div>'
         '<div>%s</div></div>' % btn('About the health check', '/software/yardi/breeze-health-check/', 'navy'), cls='tight')

b += sec('<div class="two"><div><h2>We work in the software you already use</h2>'
         '<p>You don&rsquo;t need to change systems to work with us. We log in to your existing database with named accounts you control, so your data, history and reports stay where they are.</p>'
         '<p class="sw-list"><a class="ul" href="/software/yardi/">Yardi Breeze and Voyager</a>, <a class="ul" href="/software/appfolio/">AppFolio</a>, '
         '<a class="ul" href="/software/quickbooks/">QuickBooks Online</a>, <a class="ul" href="/software/xero/">Xero</a> and <a class="ul" href="/software/sage-intacct/">Sage Intacct</a>. '
         'Also Buildium, Rent Manager, Entrata, RealPage, MRI, Propertyware, ResMan, NetSuite and Zoho Books.</p></div>'
         '<div class="photo"><img src="/assets/img/building-evening.webp?v=3" alt="Modern glass office building at dusk with street lights" width="1400" height="1125" loading="lazy"></div></div>', 'bg-grey', 'sw-sec')

TZ = ('<div class="tzc" id="tzclock" data-in-start="13" data-in-end="22" aria-live="off">'
      '<div class="tzc-head"><span class="tzc-dot"></span><span class="tzc-status">Working hours that overlap the US business day</span></div>'
      '<div class="tzc-times"><div><small>New York</small><b data-tz="America/New_York">&nbsp;</b><span data-day="America/New_York"></span></div>'
      '<div><small>Our India office</small><b data-tz="Asia/Kolkata">&nbsp;</b><span data-day="Asia/Kolkata"></span></div></div>'
      '<div class="tzc-bar" aria-hidden="true"><div class="tzc-track"></div><i class="tzc-now"></i></div>'
      '<div class="tzc-scale" aria-hidden="true"><span>12 AM</span><span>6 AM</span><span>12 PM</span><span>6 PM</span><span>12 AM</span></div>'
      '<div class="tzc-key"><span><i class="k-us"></i>US business day (ET)</span><span><i class="k-in"></i>Our team at work</span><span><i class="k-ov"></i>Both working</span></div>'
      '<p class="tzc-you"></p></div>')
b += sec('<div class="two side"><div><h2>Why clients work with us</h2>' + TZ + '</div><div class="why">%s</div></div>'
         % ''.join('<div><h3>%s</h3><p>%s</p></div>' % x for x in WHY))

b += ('<section class="sec bg-navy"><div class="wrap"><h2>How an engagement starts</h2>'
      '<p>Typically about four weeks from first call to the first close we run together.</p>%s'
      '<div class="btns" style="margin-top:40px">%s%s</div></div></section>') % (steps(ENGAGE_STEPS), btn('Book a consultation', CAL), btn('How we work', '/how-we-work/', 'ow'))

ins = [INSIGHTS[0], INSIGHTS[1], INSIGHTS[2], INSIGHTS[3]]
b += sec('<div class="two"><div><h2>See what you would receive</h2>'
         '<p style="font-size:17px">A sample monthly reporting package and a sample tenant CAM reconciliation, both built on a made-up property so you can judge the work before talking to us.</p>'
         '<div class="btns">%s%s</div><p style="margin-top:22px"><a class="lnk" href="/insights/month-end-close-checklist/">Our month-end close checklist &rarr;</a></p></div>'
         '<div class="ins"><b>From our insights</b><ul class="links">%s</ul></div></div>' % (
             btn('Sample reporting package', '/insights/sample-reporting-package/', 'navy'), btn('Sample CAM statement', '/insights/sample-cam-reconciliation/', 'on'),
             ''.join('<li><a href="%s">%s &rarr;</a></li>' % x for x in ins)), 'bg-beige')

PAGES = [page('/', 'YourFinB | Accounting for US real estate owners and property managers',
              'Property accounting, multi-entity books and controller support inside your Yardi, AppFolio or QuickBooks, by a CA-led team that works only on real estate.',
              'home', b)]
