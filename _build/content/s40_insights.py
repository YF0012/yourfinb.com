from lib import *

def table(head, rows, numcols=(), total=(), sec_rows=(), nohead=False):
    h = '' if nohead else '<thead><tr>%s</tr></thead>' % ''.join('<th%s>%s</th>' % (' class="n"' if i in numcols else '', c) for i, c in enumerate(head))
    body = ''
    for r in rows:
        cls = ' class="t"' if r[0] in total else (' class="s"' if r[0] in sec_rows else '')
        body += '<tr%s>%s</tr>' % (cls, ''.join('<td%s>%s</td>' % (' class="n"' if i in numcols else '', c) for i, c in enumerate(r)))
    return '<div class="tw"><table>%s<tbody>%s</tbody></table></div>' % (h, body)

def side_more(links):
    return ('<aside class="side"><div class="sc"><h3>Talk it through</h3><p>Discuss your portfolio, systems and close with our team.</p>%s</div>'
            '<div class="rel"><h3>More insights</h3><ul class="links">%s</ul></div></aside>'
            % (btn('Book a consultation', CAL, 'navy'), ''.join('<li><a href="%s">%s &rarr;</a></li>' % x for x in links)))

def side_sample(pdf, related):
    return ('<aside class="side"><div class="sc top"><h3>Download</h3><p>PDF version of this sample.</p>%s</div>'
            '<div class="sc"><h3>Want this every month?</h3><p>We prepare packages like this from your own system, reviewed before they reach you.</p>%s</div>'
            '<div class="rel"><h3>Related</h3><ul class="links">%s</ul></div></aside>'
            % ('<a class="btn btn-navy" href="%s" download>Download PDF</a>' % pdf, btn('Book a consultation', CAL, 'on'),
               ''.join('<li><a href="%s">%s &rarr;</a></li>' % x for x in related)))

SAMPLE_NOTE = '<span class="tag">SAMPLE</span><p class="muted">Sample only. The property, tenants and every figure are fictional, created to show the format and level of detail of our work. No client information is used.</p>'

# ---------- CAM article ----------
cam_body = '''<p>Most commercial leases ask tenants to pay their share of the property's operating costs on top of base rent. During the year the landlord bills monthly <strong>estimates</strong>. After year-end, the landlord compares what tenants paid with what they actually owe under their leases. That comparison is the CAM reconciliation, and it is usually prepared together with real estate tax and insurance recoveries.</p>
<h2>1. Start from the lease, not the ledger</h2>
<p>Every lease can define recoveries differently. Before touching the numbers, abstract each tenant's recovery terms:</p>
<ul>
<li><strong>Recoverable expenses</strong> and specific exclusions (for example capital improvements, leasing commissions, landlord's income taxes, costs covered by insurance).</li>
<li><strong>Pro-rata share</strong> and its denominator: total building area, leasable area, or occupied area.</li>
<li><strong>Gross-up</strong> provisions for variable expenses when the building isn't fully occupied.</li>
<li><strong>Caps</strong>, often on controllable expenses, and whether they are cumulative or non-cumulative.</li>
<li><strong>Base year or expense stop</strong> for gross and modified gross leases, where the tenant only pays increases above a threshold.</li>
<li><strong>Administrative or management fee</strong> on recoverable costs, and what it may be charged on.</li>
</ul>
<h2>2. Build the expense pools</h2>
<p>Pull the general ledger detail for the year and classify every recoverable account into pools: common area maintenance, real estate taxes, insurance and any others the leases define (for example a separate pool for a retail center's food court). Review the detail, not just account totals. Capital items coded to repairs and one-time legal costs are the most common errors.</p>
<h2>3. Calculate each tenant's share</h2>
<p>For a simple NNN tenant, the calculation is: pool total &times; tenant's pro-rata share, adjusted for months of occupancy. Then apply any gross-up, the cap, the admin fee and exclusions specific to that tenant. For base year tenants, compare current-year costs with the base year amount and bill only the increase.</p>
''' + table(['Example', 'Amount'], [('CAM pool (after exclusions)', '$240,000'), ('Tenant share (5,000 of 50,000 sq ft)', '10%'),
                                    ("Tenant's CAM before admin fee", '$24,000'), ('Admin fee at 10% (if the lease allows)', '$2,400'),
                                    ('Total owed', '$26,400'), ('Estimates billed during the year', '$24,600'), ('Balance due from tenant', '$1,800')],
            numcols=(1,), total=('Total owed', 'Balance due from tenant')) + '''
<h2>4. Review before anything goes out</h2>
<p>A second person should check that pro-rata shares add up sensibly across tenants, that vacant space is absorbed by the landlord (not spread to tenants), that caps were applied, and that the total billed plus the landlord's share equals the pool. Keep the support: tenants often have audit rights.</p>
<h2>5. Bill, then reset estimates</h2>
<p>Issue statements, post the billing or credit to each tenant ledger, and update next year's monthly estimates using the actual results and the new budget. Estimates that are never reset are the main reason true-ups get large and tenants push back.</p>
<div class="box"><strong>Timing matters.</strong> Many leases set a deadline for delivering the annual statement, and some limit how far back a landlord can bill. Missing those dates can mean losing the recovery.</div>
<p>If your reconciliations are late or you are unsure what leases allow, our <a class="ul" href="/solutions/cam-reconciliation/">CAM reconciliation service</a> prepares recoveries lease by lease, with review and support.</p>
<p class="small muted">This article is general information for US real estate professionals, not accounting, tax or legal advice for your situation. Accounting treatment depends on your lease terms, reporting basis and facts; confirm the approach with your CPA.</p>'''

cam_art = hero([('Home', '/'), ('Insights', '/insights/'), ('How CAM reconciliations work in commercial real estate', '')],
               'How CAM reconciliations work in commercial real estate',
               'Pro-rata shares, gross-ups, caps and base years explained step by step, with the checks that prevent tenant disputes.',
               buttons=False, byline='By Hritik Dang, Chartered Accountant &middot; Updated December 2026 &middot; 7 min read')
cam_art += '<section class="sec"><div class="wrap art"><div class="prose">%s</div>%s</div></section>' % (cam_body, side_more([
    ('/insights/common-yardi-accounting-mistakes/', 'Common Yardi accounting mistakes and how to prevent them'),
    ('/insights/multi-property-multi-entity-accounting/', 'How to manage accounting across multiple properties and entities'),
    ('/insights/property-level-month-end-close/', 'How to structure a property-level month-end close'),
    ('/insights/cre-financial-reporting-owners-lenders/', 'Commercial real estate financial reporting: what owners and lenders expect')]))

# ---------- Sample reporting package ----------
N = (1, 2, 3)
rep = SAMPLE_NOTE + '''<h2>Maple Commerce Center: monthly reporting package, November 2026</h2>
<p>Neighborhood retail and office center, 48,000 sq ft, 8 tenants. Prepared in the property's accounting system; reviewed before release.</p>
<h3>1. Commentary</h3><ul>
<li><strong>NOI was 81,325 against a budget of 85,521</strong>, a shortfall of 4,196. Revenue was 150 above budget; the gap is in operating expenses.</li>
<li><strong>Repairs and maintenance ran 2,440 over budget</strong> because of an emergency HVAC compressor replacement at Suite 103. It is recoverable through CAM under the leases and will be included in the 2026 reconciliation.</li>
<li><strong>Landscaping and snow removal ran 2,050 over budget</strong> after the early-season snow event on November 18-19.</li>
<li><strong>Capital expenditure of 12,500</strong> for parking lot resealing was approved in October and is capitalized, not recovered from tenants in 2026.</li>
<li><strong>Receivables:</strong> Summit Fitness has not paid October or November rent (30,400 outstanding). The property manager has issued a default notice; we recommend a decision on next steps before the December close. The 1,140 Harbor Dental balance over 90 days relates to a disputed 2025 CAM item and is under review.</li>
<li><strong>Occupancy:</strong> 45,600 of 48,000 sq ft leased (95.0%). Suite 105 remains vacant. One lease expires within the next 12 months (Oak &amp; Pine Architects, August 2027) and one shortly after (Lakeview Title Co., December 2027).</li></ul>
<h3>2. Income statement: actual vs. budget</h3>''' + table(
    ['November 2026', 'Actual', 'Budget', 'Variance'],
    [('Revenue', '', '', ''), ('Base rent', '89,850', '89,850', '0'), ('CAM recoveries', '13,680', '13,680', '0'),
     ('Real estate tax recoveries', '9,120', '9,120', '0'), ('Insurance recoveries', '2,280', '2,280', '0'),
     ('Late fees and other income', '450', '300', '150'), ('Total revenue', '115,380', '115,230', '150'),
     ('Operating expenses', '', '', ''), ('Repairs and maintenance', '(6,940)', '(4,500)', '(2,440)'),
     ('Landscaping and snow removal', '(3,850)', '(1,800)', '(2,050)'), ('Janitorial', '(2,100)', '(2,100)', '0'),
     ('Common area utilities', '(3,310)', '(3,400)', '90'), ('Insurance', '(2,600)', '(2,600)', '0'),
     ('Real estate taxes', '(10,000)', '(10,000)', '0'), ('Management fee (4% of revenue)', '(4,615)', '(4,609)', '(6)'),
     ('Administrative', '(640)', '(700)', '60'), ('Total operating expenses', '(34,055)', '(29,709)', '(4,346)'),
     ('Net operating income (NOI)', '81,325', '85,521', '(4,196)'), ('Below NOI', '', '', ''),
     ('Interest expense', '(24,300)', '(24,300)', '0'), ('Loan principal', '(8,900)', '(8,900)', '0'),
     ('Capital expenditure (parking lot resealing)', '(12,500)', '0', '(12,500)'), ('Tenant improvements and leasing commissions', '0', '0', '0'),
     ('Cash flow after debt service and capital', '35,625', '52,321', '(16,696)')], N,
    total=('Total revenue', 'Total operating expenses', 'Net operating income (NOI)', 'Cash flow after debt service and capital'),
    sec_rows=('Revenue', 'Operating expenses', 'Below NOI')) + \
    '<p class="tnote">Amounts in US dollars. Brackets show expenses, outflows and unfavorable variances. <strong>Basis:</strong> this statement is prepared on the accrual basis. NOI is accrued revenue less accrued operating expenses for the month. &ldquo;Cash flow after debt service and capital&rdquo; is NOI less interest, loan principal and capital spending; it is not a statement of cash flows and does not reflect timing differences such as uncollected rent or unpaid bills (see receivables in section 4).</p><h3>3. Rent roll</h3>' + table(
    ['Suite', 'Tenant', 'Sq ft', 'Share', 'Lease end', 'Monthly base rent'],
    [('101', 'Northside Pharmacy', '8,400', '17.5%', 'Jun 2031', '16,800'), ('102', 'Harbor Dental Group', '3,200', '6.7%', 'Sep 2028', '7,200'),
     ('103', 'Summit Fitness', '9,600', '20.0%', 'Mar 2030', '15,200'), ('104', 'Lakeview Title Co.', '3,600', '7.5%', 'Dec 2027', '7,650'),
     ('105', 'Vacant', '2,400', '5.0%', '-', '-'), ('201', 'Crescent Insurance Agency', '4,800', '10.0%', 'Jan 2029', '9,600'),
     ('202', 'Oak &amp; Pine Architects', '6,000', '12.5%', 'Aug 2027', '12,250'), ('203', 'Bayview Physical Therapy', '4,200', '8.8%', 'May 2029', '8,750'),
     ('204', 'Ridge Capital Advisors', '5,800', '12.1%', 'Oct 2030', '12,400'), ('', 'Total', '48,000', '100.0%', '', '89,850')],
    (2, 3, 5), total=('',)) + '<p class="tnote">Occupancy: 95.0% leased by area.</p><h3>4. Aged receivables</h3>' + table(
    ['Tenant', '0-30', '31-60', '61-90', '90+', 'Total'],
    [('Summit Fitness', '15,200', '15,200', '-', '-', '30,400'), ('Harbor Dental Group', '-', '-', '-', '1,140', '1,140'),
     ('Lakeview Title Co.', '(420)', '-', '-', '-', '(420)'), ('Total', '14,780', '15,200', '0', '1,140', '31,120')],
    (1, 2, 3, 4, 5), total=('Total',)) + \
    '<p class="tnote">The Lakeview Title Co. credit is a November prepayment, applied to December charges.</p><h3>5. Bank reconciliation summary (operating account)</h3>' + table(
    [], [('Balance per bank statement, Nov 30', '186,420'), ('Deposits in transit (1 item, cleared Dec 2)', '12,250'),
         ('Outstanding checks (3 items, all under 30 days)', '(9,870)'), ('Balance per general ledger', '188,800'), ('Unreconciled difference', '0')],
    (1,), total=('Balance per general ledger',), nohead=True) + '<h3>6. Close checklist sign-off</h3>' + table(
    ['Close step', 'Signed off by', 'Date'],
    [('Receipts posted and prepayments applied', 'Preparer', 'Dec 3'), ('Payables entered; accruals booked', 'Preparer', 'Dec 4'),
     ('Operating and deposit bank accounts reconciled', 'Preparer', 'Dec 4'), ('Security deposit liability tied to tenant ledgers', 'Preparer', 'Dec 5'),
     ('Prepaid insurance and taxes amortized', 'Preparer', 'Dec 5'), ('Reconciliations and entries reviewed', 'Reviewer', 'Dec 6'),
     ('Budget variance review and commentary', 'Reviewer', 'Dec 6'), ('Period closed in the accounting system', 'Reviewer', 'Dec 6')])

rep_page = hero([('Home', '/'), ('Insights', '/insights/'), ('Sample reporting package', '')], 'Sample monthly property reporting package',
                'What our clients receive after each month-end close: commentary first, then the income statement against budget, rent roll, receivables, bank reconciliation and close sign-off.',
                buttons=False)
rep_page += '<section class="sec"><div class="wrap art"><div class="prose">%s</div>%s</div></section>' % (rep, side_sample(
    '/assets/samples/yourfinb-sample-reporting-package.pdf?v=2',
    [('/insights/sample-cam-reconciliation/', 'Sample CAM reconciliation statement'), ('/software/yardi/breeze-health-check/', 'Free Yardi Breeze health check'),
     ('/solutions/real-estate-financial-reporting/', 'Real Estate Financial Reporting')]))

# ---------- Sample CAM ----------
cs = SAMPLE_NOTE + '''<h2>Maple Commerce Center: 2025 CAM, tax and insurance reconciliation</h2>
<p>Statement for Lakeview Title Co., Suite 104, for January 1 to December 31, 2025. Prepared under the lease dated January 1, 2023, sections 6.1 to 6.6.</p>
<h3>1. Recoverable expense pool</h3>''' + table(
    ['Common area expense pool, 2025', 'Amount'],
    [('Landscaping and snow removal', '38,400'), ('Repairs and maintenance (common areas)', '41,250'), ('Janitorial (common areas)', '25,200'),
     ('Common area utilities', '39,600'), ('Security and fire monitoring', '9,800'), ('Parking lot sweeping and striping', '8,350'),
     ('Parking lot resealing (capital, excluded by lease 6.2(c))', '12,500'), ('Leasing commissions for Suite 105 (excluded by lease 6.2(f))', '7,200'),
     ('Total common area costs per general ledger', '182,300'), ('Less: Parking lot resealing', '(12,500)'),
     ('Less: Leasing commissions for Suite 105', '(7,200)'), ('Recoverable CAM pool', '162,600')],
    (1,), total=('Total common area costs per general ledger', 'Recoverable CAM pool')) + '''
<h3>2. Lease tests applied</h3><ul>
<li><strong>Pro-rata share:</strong> 3,600 sq ft over total building area of 48,000 sq ft (7.50%). The lease uses total building area, so the vacant suite's share stays with the landlord.</li>
<li><strong>Cap on controllable expenses (lease 6.5):</strong> controllable CAM (all lines except utilities) was 123,000, under the cap of 159,600 (prior year 152,000 plus 5%). The cap is not triggered.</li>
<li><strong>Gross-up:</strong> not applied. This lease has no gross-up clause.</li>
<li><strong>Exclusions:</strong> capital improvements and leasing commissions removed as shown above.</li></ul>
<h3>3. Tenant calculation</h3>''' + table(
    ['Lakeview Title Co., Suite 104: 3,600 sq ft of 48,000 sq ft = 7.50%', 'Amount'],
    [('CAM: 162,600 &times; 7.50%', '12,195'), ('Administrative fee: 10% of tenant CAM (lease 6.4)', '1,220'),
     ('Real estate taxes: 120,000 &times; 7.50%', '9,000'), ('Insurance: 31,200 &times; 7.50%', '2,340'),
     ('Total tenant share for 2025', '24,755'), ('Less: CAM estimates (12 x $1,040)', '(12,480)'),
     ('Less: Tax estimates (12 x $750)', '(9,000)'), ('Less: Insurance estimates (12 x $190)', '(2,280)'), ('Balance due from tenant', '995')],
    (1,), total=('Total tenant share for 2025', 'Balance due from tenant')) + '''
<h3>4. 2026 estimates</h3>
<p>Monthly CAM estimate reset from $1,040 to $1,151 (2025 actual CAM plus admin fee, increased 3% per the 2026 budget). Tax and insurance estimates unchanged.</p>
<h3>5. Support available on request</h3><ul>
<li>General ledger detail for each expense line</li><li>Invoices for items over $2,500</li><li>Property tax bills and insurance premium invoices</li></ul>'''

cam_page = hero([('Home', '/'), ('Insights', '/insights/'), ('Sample CAM reconciliation', '')], 'Sample CAM reconciliation statement',
                'A tenant-level CAM, tax and insurance reconciliation, showing the expense pool, exclusions, lease tests, the calculation and next year&rsquo;s estimates.',
                buttons=False)
cam_page += '<section class="sec"><div class="wrap art"><div class="prose">%s</div>%s</div></section>' % (cs, side_sample(
    '/assets/samples/yourfinb-sample-cam-reconciliation.pdf',
    [('/insights/sample-reporting-package/', 'Sample monthly reporting package'), ('/software/yardi/breeze-health-check/', 'Free Yardi Breeze health check'),
     ('/solutions/real-estate-financial-reporting/', 'Real Estate Financial Reporting')]))

PAGES = [
    page('/insights/how-cam-reconciliations-work/', 'How CAM reconciliations work in commercial real estate',
         'Pro-rata shares, gross-ups, caps and base years explained step by step, with the checks that prevent tenant disputes.', 'insights', cam_art),
    page('/insights/sample-reporting-package/', 'Sample monthly property reporting package',
         'A sample monthly reporting package for a fictional property: commentary, income statement vs. budget, rent roll, receivables, bank reconciliation and close sign-off.',
         'insights', rep_page),
    page('/insights/sample-cam-reconciliation/', 'Sample CAM reconciliation statement',
         'A sample tenant CAM, tax and insurance reconciliation for a fictional property: expense pool, exclusions, lease tests, calculation and new estimates.',
         'insights', cam_page),
]
