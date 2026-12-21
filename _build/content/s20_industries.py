from lib import *

IND = ('Industries', '/industries/')


def _crumb(title):
    return [('Home', '/'), IND, (title, '')]


def _index():
    cards = ''.join('<article class="card scard"><h3>%s</h3><p>%s</p><a class="lnk" href="%s">Learn more &rarr;</a></article>' % (t, d, h)
                    for h, t, d in INDUSTRIES)
    body = hero([('Home', '/'), ('Industries', '')], 'Accounting for the parts of US real estate we know well',
                'Commercial owners, property managers, funds, developers, lenders and multifamily operators each keep their books differently. '
                'We work to the conventions of your part of the market, inside the system you already use.',
                [('Focus', 'US real estate only'), ('Engagement', 'Scoped to your portfolio, entities and systems')])
    body += sec('<div class="cards">%s</div>' % cards)
    return page('/industries/', 'Real estate industries we serve',
                'Outsourced accounting for US commercial real estate, property managers, private equity, developers, lenders and multifamily operators.',
                'industries', body)


PAGES = [
    _index(),

    # ---------------- Property management companies ----------------
    detail(
        '/industries/property-management-companies/', 'Accounting for property management companies',
        'Trust accounting, owner statements and distributions, management fees and month-end close for US third-party property management companies.',
        'industries', _crumb('Property Management Companies'),
        'Accounting for property management companies that hold other people&rsquo;s money',
        'A third-party manager is judged on owner statements and trust balances. We reconcile trust accounts, calculate fees and close every owner&rsquo;s books '
        'on a set calendar, with a reviewer checking balances before statements go out.',
        [('Clients', 'Residential, commercial and association managers'), ('Core work', 'Trust accounts, owner statements, fees'),
         ('Platforms', 'AppFolio, Buildium, Rent Manager, Yardi and others')],
        SAMPLE_REPORT,
        [('Trust accounts that don&rsquo;t tie', 'Bank balances, owner ledgers and tenant liabilities disagree, and nobody is sure which one is right.'),
         ('Owner statements go out late', 'Distributions wait on reconciliations that are still open in the middle of the month.'),
         ('Fees calculated by habit', 'Management, leasing and maintenance fees are charged on the wrong base or at an old rate.'),
         ('Security deposits drift', 'Deposits held, applied and returned do not agree with the deposit bank account or the tenant ledgers.'),
         ('Year-end 1099s are a scramble', 'Owner and vendor tax data is pulled together in January from incomplete records.')],
        techs=[('Trust and escrow accounting', 'Operating and trust bank accounts reconciled monthly against owner ledgers and tenant liabilities, so a three-way reconciliation is available every month.'),
               ('Owner statements and distributions', 'Owner ledgers, reserves and holdbacks reviewed before statements are issued and distributions released for your approval.'),
               ('Management and leasing fees', 'Fees calculated on the revenue base and rates in each management agreement, including minimum fees and lease-up commissions.'),
               ('Security deposits', 'Deposits recorded at move-in, tracked by tenant and reconciled to the deposit account, with move-out dispositions posted to the ledger.'),
               ('Owner and vendor 1099 data', 'Owner and vendor tax details kept current through the year, so 1099 data is ready for your filer at year end.'),
               ('Owner contributions and negative balances', 'Owners with negative cash identified early, with contribution requests prepared before bills go unpaid.'),
               ('Maintenance and owner charges', 'Work orders, markups and owner chargebacks reviewed against what each agreement allows.'),
               ('Association accounts', 'Assessment billing, receivables and reserve fund balances for the associations you manage.')],
        incl=[('Monthly', ['Trust and operating bank reconciliations', 'Owner statements and distributions for your approval', 'Management and leasing fee review',
                           'Tenant ledgers, late fees and delinquency reporting', 'Payables, approvals and payment runs']),
              ('Annual and periodic', ['Year-end owner packages', 'Owner and vendor 1099 data for your filer', 'Security deposit reconciliation and clean-up',
                                       'Support for your external accountant or auditor'])],
        sw_text='We work in AppFolio, Buildium, Rent Manager, Propertyware and Yardi, under named logins your company controls.',
        rel_exp=('Property-level accounting, payables and monthly reporting across several properties and entities for a US real estate group.', 'multi'),
        faqs=[('Do you release owner distributions?', 'No. We prepare owner statements and the distribution run; your team approves and releases payments. Control of the bank accounts stays with you.'),
              ('Can you perform a three-way trust reconciliation?', 'Yes. Each month we reconcile the trust bank balance to the book balance and to the total of owner and tenant ledgers, and flag any difference for review.'),
              ('Do you file 1099s?', 'We prepare and check the owner and vendor 1099 data in your system. Filing stays with your company or your US tax preparer.'),
              ('Do you work with association managers?', 'Yes. We handle assessment billing, receivables, payables and reserve tracking for the associations in your portfolio.')],
        rels=('AppFolio Accounting', 'Outsourced Property Accounting', 'Month-End Close Checklist'),
    ),

    # ---------------- Real estate private equity ----------------
    detail(
        '/industries/real-estate-private-equity/', 'Accounting for real estate private equity',
        'Entity and SPV books, capital activity records, waterfall support data and investor reporting packages for US real estate private equity sponsors.',
        'industries', _crumb('Real Estate Private Equity'),
        'Accounting support for real estate private equity sponsors and their property entities',
        'Each deal brings another SPV, another bank account and another set of investors. We keep entity books closed and reconciled so the numbers behind your '
        'capital accounts, waterfalls and investor reports can be relied on.',
        [('Clients', 'Sponsors, operators and family offices'), ('Structures', 'Funds, SPVs, joint ventures and holding companies'),
         ('Platforms', 'Yardi, Sage Intacct, QuickBooks Online, Xero')],
        SAMPLE_REPORT,
        [('Too many entities, too few people', 'Each new SPV adds a ledger and a bank account, and the monthly close falls further behind.'),
         ('Intercompany that doesn&rsquo;t eliminate', 'Due-to and due-from balances between entities disagree, so consolidated reports need manual fixes.'),
         ('Capital activity tracked in email', 'Contributions and distributions are recorded late or only in spreadsheets, not in the entity books.'),
         ('Investor reports built from scratch', 'Each quarter the package is reassembled by hand from property statements in different formats.')],
        techs=[('SPV and entity books', 'A separate, closed ledger for each property-owning entity, with a consistent chart of accounts across the portfolio.'),
               ('Capital calls and distributions', 'Contributions and distributions recorded in each entity&rsquo;s books and tied to bank activity and your investor records.'),
               ('Waterfall support data', 'Cash flow, contribution and distribution history prepared by entity so your team or fund administrator can run the waterfall. We do not set the terms or interpret the operating agreement.'),
               ('Investor reporting packages', 'Property and entity financial statements, NOI, debt summaries and commentary assembled on a fixed calendar.'),
               ('Intercompany and consolidation', 'Intercompany balances reconciled monthly and eliminated in consolidated reports.'),
               ('Fund administrator coordination', 'Trial balances, schedules and supporting detail delivered to your fund administrator on their timetable, with queries answered from the books.'),
               ('Asset management fees', 'Sponsor fees, acquisition fees and expense reimbursements recorded in line with the agreements you provide.'),
               ('Audit and tax support', 'Reconciled balances and schedules ready for your auditor and US tax preparer.')],
        incl=[('Entity accounting', ['Monthly close for each SPV and holding entity', 'Bank and loan reconciliations', 'Intercompany reconciliation', 'Capital contribution and distribution entries']),
              ('Reporting', ['Consolidated and entity financial statements', 'Quarterly investor reporting packages', 'Debt and covenant summaries', 'Budget versus actual by asset']),
              ('Support', ['Schedules for your fund administrator', 'Audit and tax preparer support', 'Onboarding of newly acquired entities'])],
        sw_text=None,
        rel_exp=('Entity-level accounting and intercompany corrections across multiple legal entities for a US commercial real estate group.', 'multi'),
        faqs=[('Do you calculate investor waterfalls?', 'We prepare the reconciled cash flow and capital activity data a waterfall depends on, and can build the model from terms you confirm. Interpretation of the operating agreement stays with you and your advisors.'),
              ('Can you work with our fund administrator?', 'Yes. We deliver trial balances and supporting schedules on their timetable and answer their queries from the entity books.'),
              ('Do you provide investment or tax advice?', 'No. We do accounting and reporting. Investment decisions, tax filings and legal structuring stay with your team and your US advisors.'),
              ('How do you handle new acquisitions?', 'We set up the new entity, record opening balances from the closing statement and bring it onto the same close calendar as the rest of the portfolio.')],
        rels=('Multi-Entity Accounting', 'Real Estate Financial Reporting', 'Fractional CFO Services'),
    ),

    # ---------------- Real estate developers ----------------
    detail(
        '/industries/real-estate-developers/', 'Accounting for real estate developers',
        'Project cost tracking, capitalized interest, construction draws, retainage and placed-in-service accounting for US real estate developers.',
        'industries', _crumb('Real Estate Developers'),
        'Accounting for real estate developers, from land purchase to stabilization',
        'Development accounting is about cost: what was spent, against which budget line, whether it is capitalized and how it is funded. We track it project by project '
        'and prepare the support your lenders and partners ask for.',
        [('Projects', 'Ground-up, value-add and redevelopment'), ('Core work', 'Job cost, draws, capitalization'),
         ('Platforms', 'QuickBooks Online, Xero, Sage Intacct, Yardi')],
        SAMPLE_REPORT,
        [('Costs coded to the wrong line', 'Invoices land in general expense instead of the project budget, so cost-to-complete is guesswork.'),
         ('Draw packages take days to assemble', 'Invoices, lien waivers and budget reports are gathered by hand for every lender draw.'),
         ('Interest expensed during construction', 'Interest and other carrying costs are not capitalized consistently while the project is under way.'),
         ('Retainage nobody tracks', 'Amounts held back from contractors are not recorded, so the payable is understated until the final invoice.'),
         ('No clear handover to operations', 'Costs stay in construction in progress after units or buildings are placed in service.')],
        techs=[('Project cost tracking', 'Costs coded by project and budget line, with committed costs, cost to date and cost to complete reported monthly.'),
               ('Capitalized interest', 'Interest and other carrying costs capitalized during the development period under your stated policy, with the calculation documented.'),
               ('Construction draws and lender draw packages', 'Draw requests prepared from the ledger with invoices, budget-to-actual and the supporting schedules your lender requires.'),
               ('Retainage', 'Retainage held on contractor invoices recorded as a payable and released when conditions in the contract are met.'),
               ('Placed-in-service', 'Construction in progress moved to fixed assets as buildings or phases are placed in service, with the dates and costs your tax preparer needs.'),
               ('Soft and hard costs', 'Architecture, permits, fees and other soft costs separated from hard construction costs for budget and lender reporting.'),
               ('Equity and loan funding', 'Equity contributions and loan advances recorded by project and reconciled to the funding sources in the budget.'),
               ('Lease-up and stabilization', 'Rent, operating costs and pre-opening expenses handled correctly as the property moves from development to operations.')],
        incl=[('Project accounting', ['Invoice coding by project and budget line', 'Committed cost and change order tracking', 'Retainage schedules', 'Capitalized interest calculations']),
              ('Lender and partner support', ['Monthly draw packages', 'Budget versus actual by project', 'Sources and uses reconciliation', 'Partner and lender reporting']),
              ('Completion', ['Placed-in-service entries and fixed asset records', 'Transition to operating property accounting', 'Audit and tax preparer support'])],
        sw_text='We work in your existing ledger, whether that is QuickBooks Online, Xero, Sage Intacct or Yardi, and coordinate with the construction tools your team uses.',
        faqs=[('Do you work with our general contractor&rsquo;s pay applications?', 'Yes. We record pay applications against the project budget, track retainage and check change orders against approvals before they are posted.'),
              ('Can you prepare our lender draw packages?', 'Yes. We assemble draw requests from the ledger with supporting invoices and budget reports. Your team signs and submits the draw.'),
              ('How do you decide what to capitalize?', 'We apply a capitalization policy agreed with you and your external accountant, and document each calculation so it can be reviewed.'),
              ('Do you also build development models?', 'Yes, through our financial modeling service. The model and the project ledger can then be reconciled each month.')],
        rels=('Real Estate Financial Modeling', 'Multi-Entity Accounting', 'Financial Controller Services'),
    ),

    # ---------------- Real estate lending ----------------
    detail(
        '/industries/real-estate-lending/', 'Accounting for real estate lenders',
        'Loan servicing records, interest accruals, escrow and reserve accounts, covenant testing and borrower financial spreading for US real estate lenders.',
        'industries', _crumb('Real Estate Lending'),
        'Accounting support for private real estate lenders and debt funds',
        'Private lenders need loan records that agree with the bank, accruals that are right every month and borrower reporting that is reviewed on time. '
        'We keep the books behind your loan book in order.',
        [('Clients', 'Private lenders, debt funds and family offices'), ('Loans', 'Bridge, construction and term loans'),
         ('Core work', 'Servicing records, accruals, covenants')],
        SAMPLE_REPORT,
        [('Loan ledgers out of step with the bank', 'Payments, payoffs and advances are recorded late or to the wrong loan.'),
         ('Interest accruals estimated', 'Month-end interest is rounded or skipped, so income moves between periods.'),
         ('Escrow and reserve balances unclear', 'Tax, insurance and replacement reserves held for borrowers do not agree with the bank.'),
         ('Borrower reports sit unread', 'Financial statements arrive, but nobody has time to spread them and test covenants.')],
        techs=[('Loan servicing records', 'Loan-level records of advances, payments, payoffs and fees, reconciled to bank activity and to your servicing reports.'),
               ('Interest accruals', 'Interest accrued by loan each month on the rate, day count and terms in each note, with default interest and late charges tracked separately.'),
               ('Escrow and reserves', 'Tax, insurance and capital reserve accounts held for borrowers reconciled monthly, with disbursements matched to supporting invoices.'),
               ('Covenant tests', 'Debt service coverage, loan-to-value and other covenant calculations prepared from borrower data on the definitions in each loan agreement.'),
               ('Borrower financial statement spreading', 'Borrower operating statements and rent rolls spread into a consistent format so periods and properties can be compared.'),
               ('Construction loan draws', 'Draw requests checked against the approved budget and prior draws before funds are advanced by your team.'),
               ('Origination fees and costs', 'Fees and direct costs recorded and recognized in line with the policy agreed with your external accountant.'),
               ('Investor and participant reporting', 'Loan-level and portfolio reports for your investors or participants, prepared from reconciled records.')],
        incl=[('Monthly', ['Loan ledger and bank reconciliation', 'Interest accruals by loan', 'Escrow and reserve reconciliations', 'Portfolio and investor reporting']),
              ('Borrower monitoring', ['Spreading of borrower financial statements', 'Covenant calculations and exceptions list', 'Draw review against budget']),
              ('Periodic', ['Year-end interest and 1098 data for your filer', 'Audit support schedules'])],
        sw_text=None,
        rel_exp=('Classification of appraisal-related and refinancing costs across ten commercial properties.', 'refi'),
        faqs=[('Do you make credit decisions?', 'No. We prepare records, accruals, spreads and covenant calculations. Credit decisions, waivers and enforcement stay with your team.'),
              ('Can you work with our loan servicing software?', 'Yes. We reconcile your servicing system to the general ledger and the bank each month, working under named logins you control.'),
              ('Do you handle borrower payments?', 'We record and reconcile payments. Bank accounts, payoffs and disbursements are approved and released by your team.')],
        rels=('Real Estate Financial Reporting', 'Fractional CFO Services', 'Commercial real estate financial reporting: what owners and lenders expect'),
    ),

    # ---------------- Residential and multifamily ----------------
    detail(
        '/industries/residential-and-multifamily/', 'Residential and multifamily accounting',
        'Rent and concessions, deposits, turnover costs, utility billing and delinquency for US multifamily and residential rental portfolios.',
        'industries', _crumb('Residential and Multifamily'),
        'Residential and multifamily accounting for high-volume rental portfolios',
        'Apartment communities and single-family portfolios generate a lot of small transactions: rent, concessions, fees, move-ins, move-outs and utilities. '
        'We keep them posted, reconciled and reported property by property.',
        [('Assets', 'Multifamily, single-family rental, student and senior'), ('Core work', 'Receivables, deposits, turnover'),
         ('Platforms', 'Yardi, AppFolio, Entrata, RealPage, ResMan')],
        SAMPLE_REPORT,
        [('Delinquency that doesn&rsquo;t match the ledger', 'Aged receivables include old charges, unapplied cash and balances on former residents.'),
         ('Concessions booked as reduced rent', 'Free rent and specials are netted against rent, so gross potential rent and loss to lease are unclear.'),
         ('Move-out dispositions behind', 'Deposits are not applied or refunded on time, and former-resident balances pile up.'),
         ('Turnover costs everywhere', 'Make-ready costs are coded inconsistently between repairs and capital across properties.'),
         ('Utility income not reconciled', 'Resident utility billing does not agree with what the property paid.')],
        techs=[('Rent and concessions', 'Rent charged at lease rates with concessions recorded separately, so gross potential rent, concessions and vacancy can be reported.'),
               ('Turnover costs', 'Make-ready, cleaning, paint and flooring coded consistently, with a clear policy for what is capitalized.'),
               ('Utility billing (RUBS)', 'Ratio utility billing and submetered charges reconciled to utility invoices and to the billing provider&rsquo;s reports.'),
               ('Security deposits', 'Deposits held by resident and reconciled to the ledger and deposit bank account, with move-out dispositions posted promptly.'),
               ('Delinquency', 'Aged receivables reviewed monthly, unapplied cash resolved and former-resident balances moved to collections or written off per your policy.'),
               ('Other income', 'Application, pet, parking and late fees recorded to the right accounts and reported by property.')],
        incl=[('Monthly', ['Receipt posting and resident ledger review', 'Bank and deposit account reconciliations', 'Payables and utility invoice coding', 'Property financial statements and rent roll']),
              ('Residents', ['Move-in and move-out accounting', 'Deposit dispositions', 'Delinquency and collections reporting', 'Utility billing reconciliation']),
              ('Periodic', ['Budget versus actual by property', 'Year-end support for your tax preparer'])],
        sw_text='We work in Yardi, AppFolio, Entrata, RealPage, ResMan and Buildium, inside your existing setup.',
        faqs=[('Do you work with student or senior housing?', 'Yes, where the accounting runs through a standard property management system. Tell us about any care or service revenue on the introductory call so we can scope it.'),
              ('Can you handle single-family rental portfolios?', 'Yes. We keep per-property income and expense, reconcile bank accounts and prepare owner or investor reporting by home or by portfolio.'),
              ('Do you contact residents about late rent?', 'No. We prepare delinquency reports for your site or collections team. Resident communication stays with your staff.')],
        rels=('Outsourced Property Accounting', 'AppFolio Accounting', 'How to structure a property-level month-end close'),
    ),
]
