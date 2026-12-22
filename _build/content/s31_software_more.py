from lib import *

SW = ('Software Expertise', '/software/')


def _crumb(title):
    return [('Home', '/'), SW, (title, '')]


HUB_DESC = {
    '/software/yardi/': 'Yardi Breeze, Breeze Premier and Voyager. Tenant ledgers, CAM, bank reconciliations, payables and month-end close, plus a free Breeze health check.',
    '/software/appfolio/': 'Residential, commercial and association portfolios. Trust account reconciliations, owner statements and draws, payables and month-end close.',
    '/software/quickbooks/': 'QuickBooks Online set up for property-level reporting. Classes by property, separate entity books, rent and deposit tracking and clean year-end packages.',
    '/software/xero/': 'Xero with tracking categories by property and entity. Bank reconciliations, bills, loan splits and combined portfolio reporting.',
    '/software/sage-intacct/': 'Multi-entity real estate in Sage Intacct. Entity close, dimensions by property, intercompany reconciliation and consolidated reporting.',
    '/software/buildium/': 'Trust accounting, owner statements and HOA books for residential managers. Three-way trust reconciliations, owner draws and association reporting.',
    '/software/rent-manager/': 'Residential and commercial portfolios, including CAM and recurring charges. Rent escalations checked against leases and year-end recovery reconciliations.',
    '/software/entrata/': 'Multifamily, student and affordable communities on one platform. Resident ledgers, invoice processing, delinquency tracking and community-level close.',
    '/software/realpage/': 'Multifamily accounting for OneSite and RealPage Accounting users. Resident activity reconciled to the ledger, payables, accruals and owner packages.',
    '/software/mri/': 'Commercial and residential portfolios with recoveries and lease data. CAM, tax and insurance reconciliations, lease charge review and entity close.',
    '/software/propertyware/': 'Single-family rental portfolios with owner and property-level reporting. Owner statements and distributions, turnover costs and trust reconciliations.',
    '/software/resman/': 'Multifamily and affordable housing communities. Resident balances, payables, bank reconciliations and monthly financial statements with commentary.',
    '/software/netsuite/': 'Multi-subsidiary general ledger and consolidation for real estate groups. Subsidiary close, intercompany and property system reconciliation.',
    '/software/zoho-books/': 'Smaller portfolios with reporting tags by property and entity. Bank reconciliations, rent and deposit tracking, loan splits and year-end packages.',
}


def _index():
    cards = ''.join('<article class="card scard"><h3>%s</h3><p>%s</p><a class="lnk" href="%s">Learn more &rarr;</a></article>' % (t, HUB_DESC.get(h, d), h)
                    for h, t, d in SOFTWARE)
    body = hero([('Home', '/'), ('Software Expertise', '')], 'We work in the software you already use',
                'Property accounting works the same way underneath, whichever platform holds it. We join your system, follow your setup and close the books there, '
                'so there is nothing to migrate.',
                [('Access', 'Named user logins you control'), ('Data', 'Stays in your system')])
    body += sec('<div class="cards">%s</div>' % cards)
    ocards = ''.join('<article class="card scard"><h3>%s</h3><p>%s</p><a class="lnk" href="%s">Learn more &rarr;</a></article>' % (t, HUB_DESC.get(h, d), h)
                     for h, t, d in OTHER_SW)
    body += sec('<h2>Other platforms we work in</h2>'
                '<p class="intro" style="max-width:820px">Buildium, Rent Manager, Entrata, RealPage, MRI, Propertyware, ResMan, NetSuite and Zoho Books. '
                'We work under named logins you create and can switch off at any time, and we never move your data out of your system. '
                'If your platform is not listed, tell us on the introductory call and we will explain how we would work in it.</p>'
                '<div class="cards">%s</div>'
                '<p class="note" style="margin-top:22px">Software names are trademarks of their owners. YourFinB is independent of them.</p>' % ocards, bg='bg-beige')
    return page('/software/', 'Real estate accounting software we work in',
                'Outsourced real estate accounting inside Yardi, AppFolio, QuickBooks Online, Xero, Sage Intacct and other property platforms you already use.',
                'software', body)


NOT_LICENSING = ('We focus on accounting in %s, not %s licensing or implementation. Subscriptions, configuration changes and new modules '
                 'stay with the vendor or your implementation partner.')

PAGES = [
    _index(),

    # ---------------- AppFolio ----------------
    detail(
        '/software/appfolio/', 'AppFolio accounting services',
        'Outsourced AppFolio accountants for trust reconciliations, owner statements, payables, tenant ledgers and the month-end close.',
        'software', _crumb('AppFolio Accounting'),
        'AppFolio accounting services for property managers and owners',
        'Outsourced accountants who work inside your AppFolio database: bank and trust reconciliations, owner statements and distributions, payables, '
        'tenant ledgers and a month-end close on a fixed calendar.',
        [('Products', 'AppFolio Property Manager'), ('Portfolios', 'Residential, commercial, mixed-use and associations'),
         ('Access', 'Named user logins in your AppFolio database')],
        SAMPLE_REPORT,
        [('Trust bank accounts not reconciled', 'Reconciliations are left open, so owner cash balances can&rsquo;t be trusted.'),
         ('Owner statements need rework', 'Reserves, holdbacks and owner charges are wrong, and statements are corrected after they go out.'),
         ('Bills piling up in the queue', 'Invoices wait unapproved or are paid from the wrong property.'),
         ('Unapplied receipts and old credits', 'Tenant ledgers carry balances that are no longer real.'),
         ('Deposits and move-outs behind', 'Deposit dispositions are late and former-tenant balances are never cleared.'),
         ('Fees charged at old rates', 'Management and leasing fee settings were not updated when agreements changed.')],
        techs=[('Trust and owner accounting', 'Bank reconciliations for each trust and operating account, owner ledgers, reserves and holdbacks reviewed before statements and distributions are run.'),
               ('Payables in AppFolio', 'Bill entry, coding by property, approval workflows and payment runs prepared for your sign-off.'),
               ('Fees and owner charges', 'Management, leasing and maintenance fee settings checked against each management agreement, with exceptions reported to you.'),
               ('Reporting', 'AppFolio&rsquo;s standard financial, rent roll and delinquency reports used for the monthly package, with commentary added by the reviewer.')],
        incl=[('Receivables', ['Recurring charges and lease updates', 'Receipt posting and application', 'Tenant ledger review and late fees', 'Deposit dispositions at move-out']),
              ('Payables', ['Bill entry and coding by property', 'Payment runs for your approval', 'Vendor setup and 1099 data']),
              ('Close and owners', ['Trust and operating bank reconciliations', 'Owner statements and distributions for approval', 'Year-end owner packages'])],
        exp=[('No reimplementation', 'We work in your existing AppFolio database and settings.'),
             ('Reviewed before owners see it', 'Every close is prepared by one accountant and reviewed by another before statements go out.'),
             ('A calendar you can plan around', 'Fixed dates for reconciliations, owner statements and the monthly package.')],
        sw_text=NOT_LICENSING % ('AppFolio', 'AppFolio'),
        faqs=[('Are you an AppFolio partner?', 'No. YourFinB is independent and is not an AppFolio partner or reseller. We work in your account as your outsourced accounting team.'),
              ('Do you need our AppFolio login?', 'We ask you to create named user logins for our team, with the permissions you choose. You can change or switch them off at any time.'),
              ('Do you release owner distributions?', 'We prepare the distribution run and statements. Your team approves and releases payments.'),
              ('Can you catch up reconciliations that are behind?', 'Yes. Catch-up work is quoted as a fixed project after we review the open months, and each reconciliation is prepared and reviewed.')],
        rels=('Property Management Companies', 'Outsourced Property Accounting', 'Accounting Cleanup and Migration'),
    ),

    # ---------------- QuickBooks ----------------
    detail(
        '/software/quickbooks/', 'QuickBooks accounting for real estate',
        'QuickBooks Online accounting for real estate owners: property-level classes, entity books, reconciliations and monthly reporting.',
        'software', _crumb('QuickBooks Accounting'),
        'QuickBooks Online accounting set up for property-level reporting',
        'Many owners and investors run their portfolio in QuickBooks Online. We keep it organized by property and entity, reconcile it every month and produce '
        'reports that hold up when a lender or partner asks questions.',
        [('Editions', 'QuickBooks Online, single and multiple company files'), ('Portfolios', 'Owners, investors and holding companies'),
         ('Access', 'Named user logins in your company files')],
        SAMPLE_REPORT,
        [('Properties mixed together', 'Income and expenses are not tagged by property, so there is no property-level P and L.'),
         ('One file for many entities', 'Several legal entities share a single company file and their balances are tangled.'),
         ('Bank feeds accepted without review', 'Transactions are auto-categorized and never checked, so coding errors build up.'),
         ('Rent roll lives in a spreadsheet', 'Rent charged and collected in the ledger does not agree with the rent roll.'),
         ('Loans booked as a single payment', 'Mortgage payments are not split between principal, interest and escrow.')],
        techs=[('Classes or locations by property', 'Classes, or locations where they suit better, used consistently to tag every transaction to a property, so profit and loss by property comes straight from QuickBooks.'),
               ('One company file per entity', 'Each legal entity kept in its own company file where the structure calls for it, or a single file with clear entity tagging where it does not, agreed with you and your tax preparer.'),
               ('Rent roll outside the ledger', 'Where rent is tracked in a spreadsheet or property tool, we reconcile it to QuickBooks income and receivables each month.'),
               ('Add-on apps', 'Bill pay, receipt capture and reporting apps used where you already have them, with their data reconciled back to the ledger.')],
        incl=[('Monthly', ['Bank and credit card reconciliations', 'Bill entry and coding by property', 'Rent and receivables reconciliation', 'Loan payment splits and escrow tracking']),
              ('Reporting', ['Profit and loss by property', 'Entity balance sheets', 'Budget versus actual', 'Lender and partner reports']),
              ('Periodic', ['Year-end package for your tax preparer', 'Fixed asset and depreciation schedules from your preparer'])],
        exp=[('Clean structure first', 'If classes or the chart of accounts need fixing, we agree the change with you before the first close.'),
             ('Reviewed before reported', 'Every close is prepared by one accountant and reviewed by another.'),
             ('An honest view on fit', 'If the portfolio has outgrown QuickBooks, we will tell you and help plan a move when you are ready.')],
        sw_text=NOT_LICENSING % ('QuickBooks Online', 'QuickBooks'),
        faqs=[('Are you an Intuit partner?', 'No. YourFinB is independent and is not an Intuit partner or reseller. We work in your QuickBooks company files as your outsourced accounting team.'),
              ('Should each property have its own company file?', 'Usually the split follows legal entities, not properties. Properties inside one entity are tracked with classes or locations. We agree the structure with you and your tax preparer.'),
              ('Can you clean up QuickBooks books that are behind?', 'Yes. Catch-up and clean-up work is quoted as a fixed project after a review of the open periods.'),
              ('When is it time to move off QuickBooks?', 'Usually when tenant-level billing, CAM or many entities make classes and spreadsheets hard to control. We can help plan the move; the choice of system is yours.')],
        rels=('Multi-Entity Accounting', 'Accounting Cleanup and Migration', 'Xero Accounting'),
    ),

    # ---------------- Xero ----------------
    detail(
        '/software/xero/', 'Xero accounting for real estate',
        'Xero accounting for real estate owners and managers: tracking categories by property and entity, reconciliations and monthly reporting.',
        'software', _crumb('Xero Accounting'),
        'Xero accounting with tracking categories by property and entity',
        'Xero is simple to start with and easy to let drift. We keep each organization tagged by property, reconciled every month and reporting in a way '
        'owners, lenders and tax preparers can use.',
        [('Editions', 'Xero, one organization per entity'), ('Portfolios', 'Owners, investors and smaller managers'),
         ('Access', 'Named user logins in your Xero organizations')],
        SAMPLE_REPORT,
        [('Tracking categories half used', 'Some transactions are tagged to a property, others are not, so property reports are incomplete.'),
         ('Bank rules doing the bookkeeping', 'Rules auto-code transactions that should have been reviewed, and errors repeat every month.'),
         ('Several entities, no consolidation', 'Each organization is closed on its own timetable and nobody sees the portfolio together.'),
         ('Deposits treated as income', 'Tenant security deposits are coded to revenue instead of a liability.')],
        techs=[('Tracking categories by property', 'One tracking category for property and, where useful, a second for entity, fund or region, applied to every transaction.'),
               ('One organization per entity', 'Each legal entity in its own Xero organization, with consistent charts of accounts so reports can be combined outside Xero.'),
               ('Rent roll outside the ledger', 'Rent schedules kept in a property tool or spreadsheet reconciled to Xero income and receivables each month.'),
               ('Add-on apps', 'Bill capture, payments and reporting apps from the Xero marketplace used where you already have them, reconciled back to the ledger.')],
        incl=[('Monthly', ['Bank reconciliations and bank rule review', 'Bills and payment batches for your approval', 'Rent and deposit reconciliation', 'Loan payment splits']),
              ('Reporting', ['Profit and loss by tracking category', 'Entity balance sheets', 'Combined portfolio reporting', 'Budget versus actual']),
              ('Periodic', ['Year-end package for your tax preparer', 'Support for your external accountant'])],
        exp=[('Consistent setup', 'Tracking categories and charts of accounts agreed once and applied the same way across organizations.'),
             ('Reviewed before reported', 'Every close is prepared by one accountant and reviewed by another.')],
        sw_text=NOT_LICENSING % ('Xero', 'Xero'),
        faqs=[('Are you a Xero partner?', 'No. YourFinB is independent and is not a Xero partner or reseller. We work in your Xero organizations as your outsourced accounting team.'),
              ('How many tracking categories should we use?', 'Xero allows two active tracking categories. Most real estate clients use one for property and one for entity or fund.'),
              ('Can you consolidate several Xero organizations?', 'Yes. We close each organization on the same calendar and combine them in a consolidated report with intercompany balances reconciled.'),
              ('Do you file taxes from Xero?', 'No. We prepare the year-end package for your US tax preparer, who handles filings.')],
        rels=('QuickBooks Accounting', 'Multi-Entity Accounting', 'How to manage accounting across multiple properties and entities'),
    ),

    # ---------------- Sage Intacct ----------------
    detail(
        '/software/sage-intacct/', 'Sage Intacct accounting for real estate',
        'Multi-entity real estate accounting in Sage Intacct: entity close, dimensions by property, intercompany and consolidated reporting.',
        'software', _crumb('Sage Intacct Accounting'),
        'Sage Intacct accounting for multi-entity real estate portfolios',
        'Sage Intacct suits owners and sponsors with many entities. We run the entity close, keep dimensions consistent by property and reconcile intercompany, '
        'so consolidated reports are ready on schedule.',
        [('Products', 'Sage Intacct with multi-entity setup'), ('Portfolios', 'Sponsors, owners and developers'),
         ('Access', 'Named user logins in your Intacct company')],
        SAMPLE_REPORT,
        [('Dimensions used inconsistently', 'Property, entity and project dimensions are missing on some entries, so reports do not foot.'),
         ('Intercompany left open', 'Due-to and due-from balances between entities disagree at month end.'),
         ('Entities closed at different times', 'Some periods are closed while others stay open, so consolidations change after they are sent.'),
         ('Tenant activity outside Intacct', 'Rent is managed in a property system and the summary journal entries are not reconciled.')],
        techs=[('Entities and consolidation', 'Monthly close for each entity in your Intacct company and consolidated reporting using your existing structure.'),
               ('Dimensions by property', 'Location, department, project and custom dimensions applied consistently so reports can be cut by property, fund or project.'),
               ('Intercompany', 'Intercompany transactions recorded through your configured relationships and reconciled before consolidation.'),
               ('Property system integration', 'Summary entries from your property management system reconciled to Intacct each month, line by line where needed.')],
        incl=[('Entity accounting', ['Bank and loan reconciliations', 'Payables entry and coding by dimension', 'Accruals, prepaids and journal entries', 'Period close by entity']),
              ('Consolidation', ['Intercompany reconciliation', 'Consolidated financial statements', 'Budget versus actual by property and entity']),
              ('Reporting', ['Investor and lender reporting', 'Audit and tax preparer support'])],
        exp=[('Work in your configuration', 'We use your existing entities, dimensions and reports. Configuration changes are coordinated with your Intacct administrator.'),
             ('Reviewed before reported', 'Every close is prepared by one accountant and reviewed by another.')],
        sw_text=NOT_LICENSING % ('Sage Intacct', 'Sage Intacct'),
        faqs=[('Are you a Sage partner?', 'No. YourFinB is independent and is not a Sage partner or reseller. We work in your Intacct company as your outsourced accounting team.'),
              ('Can you set up Sage Intacct for us?', 'Implementation and configuration stay with Sage or your implementation partner. We work with them on the accounting design and then run the monthly close.'),
              ('Do you work with our property management system alongside Intacct?', 'Yes. Many clients keep tenant activity in a property system and the general ledger in Intacct. We reconcile the two each month.'),
              ('How much do Sage Intacct accounting services cost?', 'We quote a fixed monthly fee after reviewing your entities, volume and reporting. Pricing is set per engagement, so we discuss it on the introductory call.')],
        rels=('Multi-Entity Accounting', 'Real Estate Private Equity', 'Financial Controller Services'),
    ),
]
