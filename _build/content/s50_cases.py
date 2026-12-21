from lib import *

idx = hero([('Home', '/'), ('Case Studies', '')], 'Selected experience in US commercial real estate',
           'What we did, how we approached it and what we can verify. Client names and confidential details are withheld.')
idx += sec('<div class="cards">%s%s%s</div><p class="note">%s</p>' % (case_card('multi'), case_card('cam'), case_card('refi'), CASE_NOTE))


def study(key, crumb, lead, sections, facts, others):
    c = CASES[key]
    h = ('<section class="hero" style="--img:url(%s)"><div class="wrap">%s<h1>%s</h1><p class="lead">%s</p></div></section>'
         % (c['img'], crumbs([('Home', '/'), ('Case Studies', '/case-studies/'), (crumb, '')]), c['title'], lead))
    body = ''
    for title, kind, items in sections:
        body += '<h2>%s</h2>' % title
        if kind == 'p': body += '<p>%s</p>' % items
        elif kind == 'dash': body += dash(items, top=True)
        elif kind == 'ol': body += '<ol>%s</ol>' % ''.join('<li>%s</li>' % x for x in items)
    body += '<p class="note">%s</p>' % CASE_NOTE
    fb = ''.join('<div><small>%s</small><b>%s</b></div>' % x for x in facts)
    h += ('<section class="sec"><div class="wrap art"><div class="prose">%s</div><aside class="side"><div class="factbox">%s</div><div>%s</div></aside></div></section>'
          % (body, fb, btn('Book a consultation', CAL, 'navy')))
    h += ('<section class="sec bg-beige"><div class="wrap"><div class="rel"><h3>More case studies</h3></div><div class="cards c2">%s</div></div></section>'
          % ''.join(case_card(k) for k in others))
    return page(c['href'], c['title'], c['body'], 'cases', h)


multi = study('multi', 'Multi-entity commercial real estate',
              'Property-level accounting, intercompany corrections, payables and monthly reporting across multiple legal entities in Yardi Breeze.',
              [('Client profile', 'p', 'A US-based commercial real estate group holding multiple commercial properties through multiple legal entities, each with its own tenants, bank accounts and commercial leases.'),
               ('Business challenge', 'p', "The group needed dedicated accounting capacity across its properties and entities. Transaction volume, the number of bank accounts and the variety of lease terms made it difficult to keep tenant ledgers, bank reconciliations and property-level reporting consistent. In one instance, rental receipts belonging to one property were deposited into another entity's bank account, creating differences between tenant ledgers, bank records and entity books."),
               ('Our responsibilities', 'dash', ['Property-level accounting in Yardi Breeze', 'Tenant ledgers and receipt posting', 'Vendor invoice processing and weekly payment runs',
                                                 'Property-level expense allocations', 'Bank reconciliations', 'Monthly financial reporting']),
               ('Approach', 'ol', ['Centralized the accounting routine for all properties around one monthly calendar and checklist.',
                                   'Coded payables and expenses consistently by property and entity.',
                                   'For the misdirected receipts, reviewed tenant receipts and bank activity, then assessed intercompany entries and reconciliation steps that kept tenant balances correct without recognizing the income twice.',
                                   'Reviewed reconciliations and reporting before release.']),
               ('Deliverables', 'dash', ['Reconciled tenant ledgers and bank accounts by entity', 'Weekly payment runs with supporting detail',
                                         'Monthly property-level financial statements', 'Documented intercompany corrections']),
               ('Verified outcomes', 'dash', ['A consistent monthly accounting routine across the portfolio.', 'Property-level financial reporting delivered on an ongoing basis.',
                                              'Cross-entity receipts corrected with an audit trail, preserving entity-level accuracy.'])],
              [('Client', 'US commercial real estate group (name withheld)'), ('Portfolio', 'Multiple commercial properties'),
               ('Structure', 'Multiple legal entities and bank accounts'), ('Platform', 'Yardi Breeze'),
               ('Services', 'Property accounting, multi-entity accounting, payables, reporting')],
              ['cam', 'refi'])

cam = study('cam', 'Property accounting and CAM',
            'Translating commercial lease terms into accurate recurring billing, and preparing CAM estimates and tenant recoveries.',
            [('Client profile', 'p', 'The same US commercial real estate group, with commercial properties whose leases carry different rent escalations, abatements, recovery provisions and management fee terms.'),
             ('Business challenge', 'p', 'Tenant billing depended on lease terms that varied from tenant to tenant: escalations, abatements, grace periods, amendments and terminations. Common area maintenance, property tax and insurance costs had to be recovered according to each lease, and estimates had to reflect actual costs so that year-end true-ups stayed reasonable.'),
             ('Our responsibilities', 'dash', ['Recurring tenant charges and contractual rent increases in Yardi Breeze', 'Late fee calculations, lease amendments and terminations',
                                               'Tenant balance reconciliations', 'Annual CAM estimates and property tax allocations',
                                               'Management fee calculations', 'Tenant-level expense recoveries under the leases']),
             ('Approach', 'ol', ['Abstracted the billing and recovery terms of each lease before changing any charges.',
                                 'Set up recurring charges, escalations and abatements in Yardi from those abstracts.',
                                 'Classified operating expenses into recoverable pools and excluded items the leases do not allow.',
                                 "Calculated each tenant's share, applied lease-specific terms and reviewed the results before statements went out."]),
             ('Deliverables', 'dash', ['Recurring charge schedules that match lease terms', 'Tenant balance reconciliations',
                                       'CAM estimates and tenant recovery calculations with support', 'Management fee calculations by property']),
             ('Verified outcomes', 'dash', ['Better alignment between lease obligations and accounting records.',
                                            'A structured, documented approach to tenant expense recovery.',
                                            'Greater visibility into recoverable expenses and less exposure to incorrect tenant billing.'])],
            [('Client', 'US commercial real estate group (name withheld)'), ('Portfolio', 'Commercial properties'),
             ('Lease types', 'Commercial leases with escalations, abatements and recoveries'), ('Platform', 'Yardi Breeze'),
             ('Services', 'Property accounting, lease billing, CAM reconciliation')],
            ['multi', 'refi'])

refi = study('refi', 'Real estate finance support',
             'Reviewing appraisal-related expenditure and classifying refinancing costs across ten properties.',
             [('Client profile', 'p', 'A US commercial real estate investment group refinancing ten commercial properties in Virginia.'),
              ('Business challenge', 'p', 'The refinancing generated appraisal and financing-related costs across ten properties. Those costs needed to be reviewed, classified consistently and documented so the books and the transaction records agreed.'),
              ('Our responsibilities', 'dash', ['Review of appraisal-related expenditure across the ten properties', 'Classification of refinancing costs',
                                                'Supporting financial documentation for the refinancing', 'Coordination with the client on accounting entries']),
              ('Approach', 'ol', ['Collected the appraisal and financing-related invoices and matched them to properties.',
                                  'Assessed the appropriate classification of each cost, consistently across properties.',
                                  'Prepared supporting schedules and documentation for the client and its advisers.',
                                  'Reviewed the entries before they were finalized.']),
              ('Deliverables', 'dash', ['Property-by-property schedule of appraisal-related expenditure', 'Classified refinancing costs with support',
                                        'Documentation for the refinancing file']),
              ('Verified outcomes', 'dash', ['Structured financial records for a multi-property refinancing.',
                                             'Accounting support beyond day-to-day property bookkeeping.',
                                             'YourFinB provided accounting support only. We did not arrange, negotiate or secure the financing.'])],
             [('Client', 'US commercial real estate investment group (name withheld)'), ('Portfolio', 'Ten commercial properties in Virginia'),
              ('Transaction', 'Multi-property refinancing'), ('Services', 'Refinancing cost review and classification, financial documentation')],
             ['multi', 'cam'])

PAGES = [page('/case-studies/', 'Case studies', 'Anonymized experience in US commercial real estate accounting: multi-entity books, CAM and lease billing, and refinancing support.', 'cases', idx),
         multi, cam, refi]
