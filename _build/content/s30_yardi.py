from lib import *

yardi = detail(
    '/software/yardi/', 'Yardi accounting services for Yardi Breeze and Voyager',
    'Outsourced Yardi accountants for Yardi Breeze, Breeze Premier and Voyager: tenant ledgers, recurring charges, payables, bank reconciliations, CAM and the close.',
    'software',
    [('Home', '/'), ('Software Expertise', '/software/'), ('Yardi Accounting', '')],
    'Yardi accounting services for Yardi Breeze and Yardi Voyager users',
    'Outsourced Yardi accountants who work inside your database every day: tenant ledgers, recurring charges, payables, bank reconciliations, CAM and a consistent month-end close, for commercial and residential portfolios.',
    [('Products', 'Yardi Breeze, Yardi Breeze Premier, Yardi Voyager'), ('Portfolios', 'Commercial, residential and mixed-use'),
     ('Access', 'Named user logins in your Yardi database')],
    HEALTH,
    [('Recurring charges out of date', 'Escalations and lease amendments not reflected, so tenants are under- or over-billed.'),
     ('Receipts on the wrong property or entity', 'Cash posted to the wrong property creates ledger and bank differences.'),
     ('Unapplied cash and open credits', "Tenant ledgers show balances that aren't real."),
     ('Bank reconciliations carried forward', 'Outstanding items that are months old and never cleared.'),
     ('CAM estimates never reset', "Year-end recoveries are large because estimates weren't updated."),
     ('Nobody owns the close', 'Periods are left open and prior months keep changing.')],
    [('Receivables', ['Tenant and lease setup from lease abstracts', 'Recurring charges and rent schedules, including escalations',
                      'Receipt posting, deposits and application of prepayments', 'Tenant ledger review, late fees and aged receivables']),
     ('Payables', ['Invoice entry and coding by property', 'Payment runs for your approval', 'Vendor setup and 1099 data']),
     ('Close and reporting', ['Bank reconciliations for operating and escrow accounts', 'Accruals, prepaids and journal entries', 'Period close in Yardi',
                              'Property and portfolio financial statements, rent rolls, budget versus actual']),
     ('Commercial', ['CAM, real estate tax and insurance recovery estimates', 'Annual recovery reconciliations and tenant statements',
                     'Lease amendment and termination updates'])],
    techs=[('Yardi Breeze', "Yardi's cloud platform for small and mid-sized portfolios. We handle tenant and lease setup, recurring charges, receipts, payables, bank reconciliations, CAM and the standard financial reports used for month-end. Breeze Premier adds functionality for larger or more complex portfolios; we work within the edition you license."),
           ('Yardi Voyager', "Yardi's enterprise platform for larger and multi-entity portfolios. We work within your existing Voyager configuration: property and entity structures, commercial recovery setups, payables workflows, bank reconciliations and your custom financial reports. Configuration changes are coordinated with your Yardi administrator."),
           ('Commercial in Yardi', "Lease charges, escalations and abatements, CAM, tax and insurance recovery estimates and annual reconciliations, using Yardi's recovery functionality where your setup supports it and documented Excel calculations where it doesn't."),
           ('Multi-entity in Yardi', "Property and entity-level reporting, intercompany coding and consolidated reports using your database's property lists and report trees.")],
    steps_=[('Scope call', 'Edition, number of properties, entities, tenants and current close.'),
            ('Database review', 'Read-only review of ledgers, recurring charges, recs and open periods.'),
            ('Transition', 'Documented procedures; first close run alongside your team.'),
            ('Monthly close', 'Fixed close calendar and reporting package from Yardi.')],
    sw_text='We focus on Yardi accounting, not Yardi licensing or implementation. Product configuration, new modules and licensing stay with Yardi or your implementation partner.',
    exp=[('Hands-on Yardi Breeze experience', 'Our team has worked in Yardi Breeze on multi-property commercial portfolios across multiple entities.'),
         ('No reimplementation', 'We work in your existing database and configuration.'),
         ('Reviewed before reported', 'Every Yardi close is prepared and then reviewed by a second accountant.')],
    rel_exp=('Yardi Breeze accounting for a multi-entity US commercial group: tenant ledgers, AP, bank reconciliations, CAM and monthly reporting.', 'multi'),
    faqs=[('Do you work in Yardi Breeze or Yardi Voyager?', 'Both. Most of our hands-on experience is in Yardi Breeze and Breeze Premier. In Voyager we work within your existing configuration and coordinate any setup changes with your Yardi administrator.'),
          ('Are you a Yardi partner or reseller?', 'No. YourFinB is independent of Yardi Systems. We do not sell licenses or implement the software; we do the accounting inside the database you already license.'),
          ('Do you need our Yardi login?', 'We ask you to create named user logins for the people on your account, with the roles you approve. We never share logins, and you can switch access off at any time. The free health check needs no login at all.'),
          ('Can you do CAM reconciliations in Yardi?', "Yes. We use Yardi's recovery functionality where your setup supports it and documented Excel calculations where it doesn't, then post the billing to tenant ledgers and reset the estimates."),
          ('Can we try you before committing?', 'Yes. Yardi Breeze users can start with the free 30-minute health check. Many clients then begin with a fixed-fee project, such as a reconciliation catch-up or a CAM reconciliation, before a monthly engagement.'),
          ('How much do Yardi accounting services cost?', 'Monthly work is quoted as a fixed fee after a short review, based on properties, entities, bank accounts, tenants and the reporting you need. Projects are quoted at a fixed fee. See how we work and price.')],
    rels=('CAM Reconciliation', 'Commercial Real Estate', 'Common Yardi accounting mistakes and how to prevent them'),
)

CHECK = [
    ('Recurring charges vs. leases', 'Do rent escalations, abatements and amendments match what each tenant is being billed?'),
    ('Unapplied cash and open credits', 'Receipts and prepayments sitting on tenant ledgers that make receivables look wrong.'),
    ('Bank reconciliations', 'Outstanding items older than a month, and reconciliations that balance only on paper.'),
    ('Security deposits', 'Does the deposit liability tie to tenant ledgers and the deposit account?'),
    ('Open periods', 'Prior months left open, so reports already sent can still change.'),
    ('CAM and recovery estimates', "Estimates that haven't been reset since the last reconciliation."),
    ('Cross-property and intercompany postings', 'Receipts or bills recorded on the wrong property or entity.'),
    ('Payables coding', 'Invoices coded to the wrong property, GL account or period.'),
]
hc = hero([('Home', '/'), ('Software Expertise', '/software/'), ('Yardi', '/software/yardi/'), ('Free health check', '')],
          'Free Yardi Breeze health check',
          'A 30-minute screen-share review of your Yardi Breeze database with a property accountant. We look for the issues that most often distort tenant balances, cash and property reporting, and tell you plainly what we find.',
          [('Format', '30-minute screen-share call'), ('Access', 'None needed. You share your screen; we never ask for a login'), ('Cost', 'Free, no obligation')],
          buttons=False)
hc += sec('<div class="two side"><div><h2>Eight things we look at in every Breeze database</h2>'
          '<p>These are the issues we see most often in Yardi Breeze. Each one can quietly distort tenant balances, cash or property-level NOI.</p>'
          '<div class="btns">%s</div></div>%s</div>' % (btn('Book your free health check', CAL, 'navy'), rg(CHECK, sans=True, one=True)))
hc += ('<section class="sec bg-navy"><div class="wrap"><h2>Simple, private and quick</h2>%s<div class="btns" style="margin-top:40px">%s</div></div></section>'
       % (steps([('Book a time', 'Pick a 30-minute slot in our calendar.'),
                 ('Share your screen', 'Open Yardi Breeze and walk us through a few standard reports. We tell you which ones.'),
                 ('Hear what we see', 'We point out issues as we find them and explain why they matter.'),
                 ('Get a short summary', "Afterwards we email a short list of what we found and what we'd fix first.")]),
          btn('Book your free health check', CAL)))
hc += sec('<div class="two side"><h2>Owners, operators and managers on Yardi Breeze</h2><div>%s<p class="small muted" style="margin-top:18px">On Yardi Voyager or AppFolio? We can do the same review there. Mention it when you book.</p></div></div>'
          % dash(['Commercial, residential or mixed portfolios on Yardi Breeze or Breeze Premier',
                  "Teams whose close runs late or whose tenant balances don't look right",
                  'Owners who have lost, or are about to lose, the person who knew the system',
                  'Anyone about to start a CAM reconciliation and unsure the data is clean'], top=True), 'bg-beige')
hc += faq([('Do you need access to our Yardi database?', 'No. You share your screen and open the reports we ask for. We never ask for a login, and we do not keep copies of anything we see.'),
           ('Is there a catch?', 'No. It is a genuine review, and the short summary is yours to use however you like. If you want help fixing what we find, we can quote for it, but there is no obligation.'),
           ('Will you sign an NDA first?', 'Yes. Send us your NDA when you book, or ask for ours, and we will sign it before the call.'),
           ('We are not on Breeze. Can we still book?', 'Yes. We run the same review in Yardi Voyager and AppFolio. Mention your system when you book so the right accountant joins the call.')],
          'Questions about the health check', sub=False)

PAGES = [yardi, page('/software/yardi/breeze-health-check/', 'Free Yardi Breeze health check',
                     'A free 30-minute screen-share review of your Yardi Breeze database with a property accountant. No login needed, no obligation.',
                     '', hc, cta=False)]
