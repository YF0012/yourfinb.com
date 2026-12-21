from lib import *

def _index():
    cards = ''.join('<article class="card scard"><h3>%s</h3><p>%s</p><a class="lnk" href="%s">Learn more &rarr;</a></article>' % (t, d, h)
                    for h, t, d in SOLUTIONS)
    body = hero([('Home', '/'), ('Solutions', '')], 'Accounting and finance solutions for US real estate',
                'From day-to-day property accounting to controller oversight and CFO-level analysis. Each engagement is scoped to your portfolio, entities and systems.',
                [('Engagement', 'Monthly retainers and fixed-scope projects'), ('Pricing', 'Custom proposal for each engagement')])
    body += sec('<div class="cards">%s</div>' % cards)
    return page('/solutions/', 'Accounting and finance solutions for US real estate',
                'Outsourced property accounting, multi-entity accounting, controller and fractional CFO services, reporting, CAM reconciliation and more for US real estate.',
                'solutions', body)

PAGES = [
    _index(),
    detail(
        '/solutions/outsourced-property-accounting/', 'Outsourced property accounting',
        'A dedicated team that runs property-level accounting inside Yardi, AppFolio, QuickBooks Online or Xero: tenant ledgers, payables, bank reconciliations, CAM and the month-end close.',
        'solutions',
        [('Home', '/'), ('Solutions', '/solutions/'), ('Outsourced Property Accounting', '')],
        'Outsourced property accounting for owners and operators who need the books right every month',
        'A dedicated team that runs your property-level accounting inside the system you already use, from tenant ledgers and payables to bank reconciliations, CAM and a consistent month-end close.',
        [('Built for', 'Commercial owners, operators and property managers'), ('Works in', 'Yardi, AppFolio, QuickBooks Online, Xero and more'),
         ('Engagement', 'Monthly retainer, scoped to your portfolio')],
        SAMPLE_REPORT,
        [('The close keeps slipping', 'Statements arrive late in the month, so decisions are made on numbers that are already stale.'),
         ("Tenant ledgers don't tie", 'Open balances, unapplied receipts and old prepayments make it hard to know who actually owes what.'),
         ('Reconciliations are behind', 'Bank accounts across properties go unreconciled for weeks, and small differences become large investigations.'),
         ('One accountant holds everything', 'When a key person leaves or takes leave, the process leaves with them.'),
         ('Properties are booked differently', 'Each property follows its own habits, so portfolio reporting takes manual rework.')],
        [('Receivables and tenant accounting', ['Recurring charges and rent schedules', 'Receipt posting and application', 'Tenant ledger review and aged receivables',
                                                 'Late fees and adjustments per lease terms', 'Security deposit tracking and reconciliation']),
         ('Payables', ['Invoice coding by property and GL account', 'Approval routing support and payment runs', 'Vendor statements and 1099 data preparation',
                       'Recurring expense accruals']),
         ('Reconciliations and close', ['Operating, escrow and security deposit bank reconciliations', 'Balance sheet reconciliations',
                                        'Prepaids, accruals and fixed asset roll-forwards', 'Month-end close checklist with review sign-off']),
         ('Reporting', ['Property-level income statements and balance sheets', 'Rent roll and aged receivables', 'Budget versus actual by property',
                        'Monthly reporting package with commentary'])],
        steps_=[('Scope call', 'We review your portfolio, entities, system and current close process.'),
                ('System review', 'Read-only access to review ledgers, reconciliations and open items.'),
                ('Transition', 'Documented procedures, a parallel close with your team, then handover.'),
                ('Ongoing close', 'Monthly close calendar, review sign-off and reporting package.')],
        sw_text='We work in Yardi Breeze, Yardi Voyager, AppFolio, QuickBooks Online and Xero, along with other property platforms. You keep your current system.',
        exp=[('A close you can plan around', 'A fixed monthly calendar with defined cut-offs, review steps and a delivery date for your reporting package.'),
             ('Two levels of review', 'Every close is prepared by one accountant and reviewed by another before it reaches you.'),
             ('Continuity built in', 'Your account is documented and covered by more than one person, so knowledge does not sit with a single employee.'),
             ('Your system, your data', "We work inside your accounting platform under named user logins. Nothing is moved to a system you don't control.")],
        rel_exp=('Property-level accounting for a US commercial group with multiple properties and legal entities in Yardi Breeze.', 'multi'),
        faqs=[('Do we need to change our accounting software?', 'No. We work inside the system you already use, under named user logins that you create and can switch off at any time. Your data, history and reports stay where they are.'),
              ('Who approves payments?', 'You do. We prepare invoices, coding and payment runs for your approval; releasing payments and controlling bank accounts stays with your team.'),
              ('How is the monthly fee set?', 'After a short review of your portfolio we quote a fixed monthly fee in writing, based on the number of properties, entities, bank accounts, tenants and the reporting you need. There are no hourly surprises.'),
              ('Can you work alongside our in-house team?', 'Yes. Many clients keep an in-house controller or bookkeeper. We agree in writing which tasks we own and which stay with your team, and we work to your close calendar.')],
        rels=('CAM Reconciliation', 'Multi-Entity Accounting', 'Financial Controller Services'),
    ),
]
