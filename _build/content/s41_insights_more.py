from lib import *

BYLINE = 'By Hritik Dang, Chartered Accountant &middot; Updated December 2026 &middot; %d min read'
DISCLAIMER = ('<p class="muted small" style="margin-top:36px">This article is general information for US real estate professionals, '
              'not accounting, tax or legal advice for your situation. %s; confirm the approach with your CPA.</p>')

_TITLES = dict(INSIGHTS)


def _rel_list(paths, h='More insights'):
    li = ''.join('<li><a href="%s">%s &rarr;</a></li>' % (p, _TITLES.get(p) or t) for p, t in
                 ((x, '') if isinstance(x, str) else x for x in paths))
    return '<div class="rel"><h3>%s</h3><ul class="links">%s</ul></div>' % (h, li)


def _talk():
    return ('<div class="sc"><h3>Talk it through</h3><p>Discuss your portfolio, systems and close with our team.</p>%s</div>'
            % btn('Book a consultation', CAL, 'navy'))


def article(path, title, standfirst, minutes, body_html, more, disclaimer_mid=None):
    """Build an insight article page: hero with byline, two-column body with sidebar."""
    mid = disclaimer_mid or 'Accounting treatment depends on your lease terms, reporting basis and facts'
    b = hero([('Home', '/'), ('Insights', '/insights/'), (title, '')], title, standfirst, buttons=False,
             byline=BYLINE % minutes)
    b += sec('<div class="art"><div class="prose">%s%s</div><aside class="side">%s%s</aside></div>'
             % (body_html, DISCLAIMER % mid, _talk(), _rel_list(more)))
    return page(path, title, standfirst, 'insights', b)


def _table(head, rows, total=None, num=True):
    th = ''.join('<th%s>%s</th>' % (' class="n"' if i and num else '', h) for i, h in enumerate(head))
    tr = ''.join('<tr>%s</tr>' % ''.join('<td%s>%s</td>' % (' class="n"' if i and num else '', c) for i, c in enumerate(r)) for r in rows)
    if total:
        tr += '<tr class="t">%s</tr>' % ''.join('<td%s>%s</td>' % (' class="n"' if i and num else '', c) for i, c in enumerate(total))
    return '<div class="tw"><table><thead><tr>%s</tr></thead><tbody>%s</tbody></table></div>' % (th, tr)


def _ul(items):
    return '<ul>%s</ul>' % ''.join('<li>%s</li>' % x for x in items)


P_CAM = '/insights/how-cam-reconciliations-work/'
P_CLOSE = '/insights/property-level-month-end-close/'
P_YARDI = '/insights/common-yardi-accounting-mistakes/'
P_OUT = '/insights/when-to-outsource-property-accounting/'
P_MULTI = '/insights/multi-property-multi-entity-accounting/'
P_REP = '/insights/cre-financial-reporting-owners-lenders/'
P_TI = '/insights/tenant-improvements-landlord-accounting/'

# ---------------------------------------------------------------- 1. month-end close
_close = (
    '<p>A property-level close turns a month of rent, receipts, invoices and bank activity into statements an owner can rely on. '
    'When the close has no structure, it drifts: reconciliations wait, accruals are guessed and the reporting package arrives '
    'when the next month is already half over. The fix is less about working harder and more about doing the same steps in the '
    'same order, with clear cut-offs and a second person reviewing the result.</p>'

    '<h2>1. Set a close calendar and publish it</h2>'
    '<p>Write down, by business day, when each step happens and who owns it. A typical calendar for a small to mid-sized portfolio looks like this:</p>'
    + _ul(['<strong>Day 1&ndash;2:</strong> receipts posted through month-end, bank feeds and statements downloaded, payables cut-off applied.',
           '<strong>Day 3&ndash;4:</strong> accruals, prepaids and recurring journal entries; bank and balance sheet reconciliations.',
           '<strong>Day 5&ndash;6:</strong> review of reconciliations, tenant ledgers and the income statement against budget.',
           '<strong>Day 7&ndash;8:</strong> corrections, period lock and the reporting package with commentary.'])
    + '<p>The exact days matter less than agreeing them with the owner or asset manager and keeping to them every month.</p>'

    '<h2>2. Apply cut-offs to receipts and payables</h2>'
    '<p>Cut-offs decide which month a transaction belongs to. For receipts, post everything deposited through the last day of the month, '
    'and decide how to treat payments received by a lockbox or portal that settle a day or two later. For payables, invoices dated '
    'and services received in the month belong in the month, whether or not the bill has been entered yet. Agree a date after which '
    'late invoices are accrued instead of entered, so the close does not wait on vendors.</p>'

    '<h2>3. Finish receivables before you reconcile</h2>'
    '<p>Tenant ledgers should be clean before the bank reconciliation is attempted. That means:</p>'
    + _ul(['Every receipt applied to the correct charge, with unapplied cash investigated rather than left as a credit.',
           'Recurring charges reviewed for leases that started, ended or changed during the month.',
           'Late fees and other lease-based charges posted according to the lease, not by habit.',
           'Aged receivables reviewed, with notes on balances over 60 days and any write-off proposals sent for approval.'])

    + '<h2>4. Record payables and accruals</h2>'
    '<p>Enter approved invoices with the correct property and GL account. Then accrue what is known but not yet billed: utilities, '
    'contracted services, management fees and payroll allocations are the usual items. Reverse last month&rsquo;s accruals so the same '
    'cost is not counted twice. Amortize prepaid insurance and taxes from a schedule rather than estimating each month.</p>'

    '<h2>5. Reconcile cash and the balance sheet</h2>'
    '<p>Reconcile every bank account, including operating, security deposit and any reserve or escrow accounts. Outstanding items '
    'older than a month should be explained. Then reconcile the balance sheet accounts that carry risk:</p>'
    + _ul(['<strong>Security deposits:</strong> the deposit liability per tenant ledgers should tie to the GL and, where held separately, to the deposit bank account.',
           '<strong>Prepaid rent:</strong> tie to tenant credits on the rent roll.',
           '<strong>Accounts payable and accruals:</strong> tie to the aged payables report and the accrual schedule.',
           '<strong>Escrows and reserves:</strong> tie to lender statements.',
           '<strong>Straight-line rent receivable</strong> for commercial properties, where you report on that basis.'])

    + '<div class="box"><strong>Prepare and review separately.</strong> The person who prepares a reconciliation should not be the person who '
    'signs it off. A reviewer who looks at every reconciliation, even briefly, catches most of the errors that otherwise surface at year-end.</div>'

    '<h2>6. Review, lock and report</h2>'
    '<p>Review the income statement against budget and the prior month, and investigate variances above an agreed threshold. '
    'Once corrections are posted, lock the period in your accounting system so later entries cannot change reported numbers without '
    'someone deciding to reopen it. Then issue the reporting package: income statement, balance sheet, budget variance with commentary, '
    'rent roll, aged receivables and aged payables. Keep the same format each month so owners can compare periods quickly.</p>'
    '<p>Finally, keep a list of open items from each close and carry it into the next month. Items that stay on the list for more than one cycle should be raised with the owner rather than left to age.</p>'

    '<p>If your close regularly runs past the middle of the month, our <a class="ul" href="/solutions/outsourced-property-accounting/">outsourced '
    'property accounting service</a> runs it on a fixed calendar with preparer and reviewer sign-off. You can also use our '
    '<a class="ul" href="/insights/month-end-close-checklist/">month-end close checklist</a> to set up your own.</p>'
)

# ---------------------------------------------------------------- 2. Yardi mistakes
_yardi = (
    '<p>Yardi is a capable system, but it only reports what has been set up and posted correctly. Most problems we see in Yardi Breeze '
    'and Voyager databases are not software faults. They come from setup decisions made in a hurry, habits that differ between staff, '
    'and month-end steps that get skipped when the team is busy. The good news is that most of them can be prevented with a few routine checks.</p>'

    '<h2>1. Charge codes mapped to the wrong GL accounts</h2>'
    '<p>Every charge code points to an income account. When a new code is created quickly (for example for a one-off fee) it is often '
    'mapped to a general &ldquo;other income&rdquo; account, or to the wrong recovery account. Over time, rent, recoveries and fees blur together '
    'on the income statement. Review the charge code list once a year and whenever a new code is added, and confirm the mapping matches your chart of accounts.</p>'
    '<p>Recovery charge codes deserve particular care. If CAM, real estate tax and insurance estimates post to one combined account, the year-end reconciliation has to start by untangling them.</p>'

    '<h2>2. Unapplied receipts and open credits</h2>'
    '<p>Receipts posted without being applied to specific charges leave tenants showing both a balance owed and a credit. Aged receivables '
    'then overstate what is actually due, and collection efforts go to the wrong tenants. Typical causes are partial payments, prepayments '
    'and receipts posted to the wrong tenant. Review unapplied cash every month and clear it before the close.</p>'
    '<p>When unapplied cash cannot be matched, record what you know: the payer, the amount, the date and what was tried. A short note on the tenant ledger saves the next person from repeating the investigation.</p>'

    '<h2>3. Recurring charges that no longer match the lease</h2>'
    '<p>Rent steps, renewals and recovery estimate changes all need to be reflected in recurring charges. When they are not, Yardi bills '
    'the old amount and the difference shows up months later as a dispute or a write-off. A simple control is to compare the rent roll '
    'with the lease abstracts for every lease that had an event in the month: a new lease, renewal, amendment, step or move-out.</p>'

    '<h2>4. Bank reconciliations left open</h2>'
    '<p>Yardi lets you complete the month without finishing the bank reconciliation. Outstanding items then accumulate, voided checks '
    'stay on the list and duplicate entries go unnoticed. Reconcile every property bank account each month, including security deposit '
    'accounts, and investigate any item older than 60 days.</p>'
    '<p>Pay particular attention to checks that never clear. A check outstanding for several months may need to be reissued or voided, and older items may fall under state unclaimed property rules. Confirm the treatment with your CPA rather than simply voiding it.</p>'

    '<div class="box"><strong>Watch the posting period.</strong> In Yardi each transaction has a post month as well as a date. Entries '
    'posted to a closed or future period are a common reason the balance sheet and the bank reconciliation do not agree.</div>'

    '<h2>5. Inconsistent property and entity setup</h2>'
    '<p>When properties are set up differently, with different account trees, report books or naming, portfolio reports need manual '
    'adjustments. Agree one standard for new properties: the account tree, accrual and cash books if you use both, required property '
    'attributes and how entities are linked. Apply it at onboarding, not after the first close.</p>'
    '<p>The same applies to vendors. Duplicate vendor records, such as one vendor set up twice under slightly different names, split spending, make 1099 reporting harder and increase the chance of paying the same invoice twice. Search for an existing vendor before creating a new one, and merge duplicates periodically.</p>'

    '<h2>6. Periods that are never locked</h2>'
    '<p>If past periods remain open, a correction posted today can change statements that were already sent to owners or lenders. '
    'Close each period once the reporting package is issued, and agree who can reopen it and when.</p>'
    '<p>None of these checks takes long on its own. Built into the close calendar as a short monthly routine (charge codes and vendors when they are created, unapplied cash and recurring charges before the close, bank reconciliations and period lock at the end), they keep the database reliable and make year-end, CAM reconciliations and audits much easier.</p>'

    '<p>If you use Yardi Breeze and suspect some of these issues, our <a class="ul" href="/software/yardi/breeze-health-check/">free Yardi '
    'Breeze health check</a> is a 30-minute review with a property accountant. For ongoing work, see our '
    '<a class="ul" href="/software/yardi/">Yardi accounting services</a>.</p>'
)

# ---------------------------------------------------------------- 3. when to outsource
_out = (
    '<p>Most real estate owners start with a bookkeeper or a property manager keeping the books. That works until the portfolio adds '
    'properties, entities, lenders or investors faster than the accounting function grows. Outsourcing is one answer; hiring is another. '
    'This guide sets out the signals that the current arrangement is not keeping up, and how to decide between the options.</p>'
    '<p>There is no single portfolio size at which outsourcing becomes the right answer. The signals below are more useful than a property count.</p>'

    '<h2>1. The close no longer finishes on time</h2>'
    '<p>If monthly statements arrive after the middle of the following month, owners make decisions on stale numbers and problems are '
    'found late. A late close is often the first sign that the work has outgrown the people doing it.</p>'
    '<p>Look at the last six months. If the date the package goes out keeps moving later, or each package arrives with corrections to the prior month, the issue is capacity or process, not a one-off.</p>'

    '<h2>2. Reconciliations are behind</h2>'
    '<p>Bank and balance sheet reconciliations are the work most easily postponed. When several months are outstanding, small '
    'differences become investigations, and lenders or auditors ask questions that take weeks to answer.</p>'
    '<p>Ask how many accounts are reconciled to the current month and how many are a month or more behind. The answer usually tells you more than any other single question.</p>'

    '<h2>3. Knowledge sits with one person</h2>'
    '<p>If one accountant knows how every property is booked, a resignation or a long absence stops the close. Outsourcing to a team '
    'with documented procedures and more than one person on the account reduces that risk.</p>'
    '<p>Ask whether someone new could run next month&rsquo;s close from what is written down today. If the answer is no, the process depends on memory rather than procedures.</p>'

    '<h2>4. The work has become specialist</h2>'
    '<p>Commercial leases bring CAM reconciliations, straight-line rent and tenant improvement accounting. Multiple entities bring '
    'intercompany balances and consolidations. Lenders bring covenant reporting. A generalist bookkeeper may not have done this work before.</p>'
    '<p>None of this is unusual, but each area has its own rules, and errors tend to be found only when a tenant, lender or auditor asks for support.</p>'

    '<h2>5. Compare the options honestly</h2>'
    + _table(['Option', 'Usually suits'],
             [['Hire an in-house accountant', 'Portfolios large enough to keep a full-time specialist busy, with a manager to review their work'],
              ['Rely on the property manager', 'Simple residential portfolios where the manager&rsquo;s standard reporting is enough'],
              ['Outsource to a specialist team', 'Growing or complex portfolios that need consistent review and specialist skills without adding headcount'],
              ['Mix of in-house and outsourced', 'Owners with a controller who wants capacity for the transactional work and close']], num=False)
    + '<p>Outsourcing does not have to mean handing over control. A good arrangement keeps you in your own system, with payment '
    'approval and bank access staying with your team.</p>'
    '<p>Cost matters, but compare like with like. An in-house hire brings salary, benefits, recruiting time and the need for a reviewer. An outsourced team brings a monthly fee and a handover period. Neither is right for every portfolio.</p>'

    '<div class="box"><strong>Ask about review.</strong> Whoever does the work, ask who checks it. A close prepared and reviewed by the '
    'same person is the arrangement most likely to let errors through.</div>'

    '<h2>6. What to look for in a provider</h2>'
    + _ul(['Experience in the software you use and with your property types.',
           'A written scope and fixed monthly fee, so responsibilities are clear.',
           'Named user logins in your system that you control and can revoke.',
           'Separate preparer and reviewer for every close.',
           'A documented handover, and a parallel close before they take over.'])
    + '<p>Expect the first few months to involve more of your time, not less: answering questions, approving procedures and reviewing the first closes side by side. After the handover, your role should narrow to approvals, decisions and a regular review call.</p>'
    + '<p>If these signals sound familiar, our <a class="ul" href="/solutions/outsourced-property-accounting/">outsourced property '
    'accounting service</a> is built for owners and operators in this position. <a class="ul" href="/how-we-work/">How we work and pricing</a> '
    'explains the engagement in more detail.</p>'
)

# ---------------------------------------------------------------- 4. multi-entity
_multi = (
    '<p>Real estate is usually owned through separate legal entities: one LLC per property, a holding company above them and sometimes '
    'a management company alongside. Each entity needs its own books, bank accounts and, often, its own tax return. When the accounting '
    'does not respect those boundaries, the result is intercompany balances nobody can explain and consolidated reports that do not tie.</p>'
    '<p>The practices below apply whether you own three properties or thirty, and whichever accounting system you use.</p>'

    '<h2>1. Map the structure before you set up the books</h2>'
    '<p>Draw the ownership chart: every entity, what it owns, who owns it and which bank accounts it holds. Then decide how the '
    'accounting system will mirror it. In Yardi and Sage Intacct that usually means one property or entity per legal entity; in '
    'QuickBooks Online or Xero it may mean separate files, or one file with tracking by class or category where the entities allow it. '
    'Confirm the approach with your CPA, because tax reporting depends on it.</p>'
    '<p>Keep the chart up to date as the portfolio changes. Acquisitions, refinancings and new partners often add entities, and each one needs its books opened from the right date, with opening balances that agree to the closing or settlement statement.</p>'

    '<h2>2. Use one chart of accounts</h2>'
    '<p>Every entity should use the same account numbers and names, even if some accounts are unused. A common chart makes '
    'consolidation a mechanical step and lets you compare properties side by side.</p>'
    '<p>Where properties genuinely differ, for example retail with recoveries and residential without, add accounts rather than reusing existing ones for a different purpose. A consistent chart also makes budgeting and benchmarking across the portfolio possible.</p>'

    '<h2>3. Record intercompany transactions on both sides</h2>'
    '<p>When the holding company pays a property&rsquo;s insurance, or one property&rsquo;s bank account covers another&rsquo;s invoice, '
    'two sets of books are affected. Record a due-to in one entity and a matching due-from in the other, on the same date and for the same amount.</p>'
    + _table(['Intercompany check', 'Entity A', 'Entity B'],
             [['Due from Entity B', '$18,500', ''],
              ['Due to Entity A', '', '($18,500)']],
             ['Difference', '$0', ''])
    + '<p>Reconcile intercompany balances every month. A difference that appears this month is easy to trace; one that has built up '
    'for a year is not.</p>'
    '<p>Common sources of differences are entries recorded in only one entity, different dates either side of month-end, and payments recorded against the wrong entity. Settle balances periodically, by transfer or by a documented contribution or distribution, so they do not grow indefinitely.</p>'

    '<div class="box"><strong>Keep cash in its own entity.</strong> Paying one entity&rsquo;s bills from another entity&rsquo;s account '
    'is sometimes unavoidable, but it should be the exception, recorded as intercompany, and settled regularly. Lenders and partners '
    'often expect each entity&rsquo;s cash to stay separate.</div>'

    '<h2>4. Allocate shared costs on a stated basis</h2>'
    '<p>Payroll, insurance policies covering several properties and shared software need to be allocated. Choose a basis (square '
    'footage, units, revenue or time) and write it down, so the same method is applied every month and can be explained to partners.</p>'
    '<p>Review the basis at least annually. When a property is sold or a new one acquired, the allocation percentages change, and an out-of-date basis quietly shifts costs between owners.</p>'

    '<h2>5. Consolidate and eliminate</h2>'
    '<p>Where you report on a combined or consolidated basis, intercompany balances and intercompany income and expense, such as '
    'management fees charged by an affiliate, are eliminated. Keep the elimination entries in a schedule that ties back to each '
    'entity&rsquo;s books, so the consolidated report can be traced line by line.</p>'
    '<p>Ownership percentages matter too. Where partners hold different interests in different entities, investor reports may need to show each partner&rsquo;s share rather than a simple total, and distributions need to follow the operating agreements. Agree the reporting basis with your CPA and partners early, not at year-end.</p>'
    '<p>Finally, keep a short entity register alongside the books: legal name, EIN, state of formation, bank accounts, lenders and who signs. It makes the monthly close, tax filings and lender requests easier, and it is the first document a new accountant or auditor will ask for.</p>'

    '<p>If your entities have drifted apart or intercompany balances no longer agree, our <a class="ul" href="/solutions/multi-entity-accounting/">'
    'multi-entity accounting service</a> keeps entity-level books, reconciles intercompany balances and prepares consolidated reporting.</p>'
)

# ---------------------------------------------------------------- 5. CRE reporting
_rep = (
    '<p>Owners, partners and lenders read the same property numbers for different reasons. An owner wants to know how the asset is '
    'performing and why; a lender wants evidence that the loan is covered and the covenants are met. A good reporting package answers '
    'both without making either reader dig through the general ledger.</p>'
    '<p>The package also protects you. Clear, consistent reports reduce the questions that follow each month, and make refinancings, sales and audits faster because the history is already explained.</p>'

    '<h2>1. What owners expect each month</h2>'
    + _ul(['<strong>Income statement</strong> by property, with month and year-to-date columns.',
           '<strong>Budget versus actual</strong> with short written commentary on the variances that matter.',
           '<strong>Balance sheet</strong> with reconciled cash, deposits, receivables and payables.',
           '<strong>Rent roll</strong> showing tenants, lease dates, rent and occupancy.',
           '<strong>Aged receivables</strong> with notes on collection status for material balances.',
           '<strong>Aged payables</strong> and upcoming significant payments.'])
    + '<p>Larger portfolios usually add a portfolio summary on top: occupancy, net operating income and cash by property on one page, with the property detail behind it. Investors in a fund or syndication may also expect capital account summaries and distribution history, usually quarterly. Owners vary in how much detail they want, so agree the contents at the start and write them down.</p>'

    + '<h2>2. What lenders typically ask for</h2>'
    '<p>Requirements are set by the loan documents, so start there. Common items include:</p>'
    + _ul(['Quarterly or annual operating statements, sometimes on a lender-specified template.',
           'A certified rent roll as of a stated date.',
           'Debt service coverage ratio (DSCR) and, where required, debt yield or loan-to-value calculations.',
           'Evidence of real estate tax and insurance payments, and reserve or escrow balances.',
           'Annual financial statements, which some loans require to be reviewed or audited by a CPA.'])

    + '<div class="box"><strong>Read the definitions.</strong> Loan documents often define net operating income for covenant purposes '
    'differently from your income statement, for example excluding certain non-recurring items or applying a management fee floor. '
    'Calculate covenants using the loan&rsquo;s definitions, not your own.</div>'
    '<p>Keep a reporting calendar for every loan: what is due, by when, in what format and who signs. Missed reporting deadlines can be a technical default under some loan agreements, even when the property is performing well.</p>'

    '<h2>3. Explain variances, do not just show them</h2>'
    '<p>A budget variance column without commentary leaves the reader to guess. For each material variance, say what happened and '
    'whether it is timing or permanent: &ldquo;Repairs over budget by $12,000 due to roof repair at Building B; one-off.&rdquo; Agree a '
    'threshold so commentary covers what matters and not every line.</p>'
    '<p>Commentary is also the place to flag what is coming: a large tenant&rsquo;s lease expiry, a planned capital project or a tax reassessment. Owners and lenders prefer to hear about these before they show up in the numbers.</p>'

    '<h2>4. Keep the format stable</h2>'
    '<p>Use the same layout, account groupings and order every month. Readers learn where to look, and period-to-period comparison '
    'becomes quick. If the format has to change, say so in the package.</p>'
    '<p>Consistency also applies to the basis of accounting. If the books are kept on an accrual basis but an owner wants cash-basis reports, or the reverse, state clearly which basis each report uses and reconcile between them where both are needed.</p>'

    '<h2>5. Tie everything back</h2>'
    '<p>Every number in the package should agree to the closed books: rent roll to tenant ledgers, receivables to the balance sheet, '
    'covenant calculations to the income statement with documented adjustments. Reports built from separate spreadsheets that '
    'do not tie are the most common reason lenders and partners lose confidence.</p>'
    '<p>Keep a short tie-out checklist with each package, showing that each report was agreed to the books and who checked it. It takes a few minutes and answers most follow-up questions before they are asked.</p>'
    '<p>When a lender or partner asks a question, answer it in writing and, where it reveals a gap, add the answer to next month&rsquo;s package. Over a few cycles the package settles into a format that answers its readers&rsquo; questions in advance.</p>'

    '<p>Our <a class="ul" href="/solutions/real-estate-financial-reporting/">real estate financial reporting service</a> prepares property, '
    'portfolio, lender and investor packages from your closed books. See a <a class="ul" href="/insights/sample-reporting-package/">sample '
    'monthly reporting package</a> for the format.</p>'
)

# ---------------------------------------------------------------- 6. tenant improvements
_ti = (
    '<p>When a landlord agrees to fund improvements to a tenant&rsquo;s space, the accounting depends on who owns the improvements and '
    'what the money was actually spent on. The same check written to a contractor or to a tenant can be a fixed asset of the landlord '
    'or a lease incentive that reduces rental income. Getting the classification right at the start avoids restatements later.</p>'

    '<h2>1. Decide who owns the improvements</h2>'
    '<p>The lease and the facts decide ownership, not the label on the invoice. Improvements are generally treated as the '
    'landlord&rsquo;s asset when they are general-purpose and likely to be useful to the next tenant (for example HVAC, walls and '
    'restrooms built to a building standard) and the landlord controls them. They are more likely to be the tenant&rsquo;s when they '
    'are specific to the tenant&rsquo;s business or the tenant controls the work and keeps the benefit. Document the reasoning for each lease.</p>'
    '<p>Ownership can also differ within one project: a building-standard HVAC upgrade may be the landlord&rsquo;s asset while specialized fixtures in the same space are the tenant&rsquo;s. Split the costs where the facts support it.</p>'

    '<h2>2. Landlord-owned improvements: capitalize and depreciate</h2>'
    '<p>If the landlord owns the improvements, the cost is capitalized as a fixed asset of the property. For financial reporting, it is '
    'depreciated over the shorter of its useful life and the remaining lease term, since its value to the landlord is often tied to that '
    'lease. Tax depreciation follows separate rules and should be confirmed with your CPA.</p>'
    '<p>Costs to capitalize typically include construction, architect and engineering fees, and permits directly related to the work. Routine repairs and the landlord&rsquo;s general overhead are expensed. Depreciation begins when the improvements are placed in service, usually when the space is ready for the tenant&rsquo;s use.</p>'

    '<h2>3. Tenant-owned improvements: a lease incentive</h2>'
    '<p>If the improvements belong to the tenant, a payment the landlord makes towards them, or a cash allowance the tenant may spend as it '
    'chooses, is generally a lease incentive. Under ASC 842, a lessor treats lease incentives as a reduction of lease income: the '
    'incentive is recorded as an asset and amortized against rental revenue, usually on a straight-line basis over the lease term.</p>'
    '<p>Amortization generally begins at lease commencement; an incentive paid earlier is held on the balance sheet until then. Leases with free rent periods or rent steps also need a straight-line rent adjustment, and both schedules should use the same lease term.</p>'
    + _table(['Example: tenant-owned improvements', 'Amount'],
             [['Allowance paid to tenant', '$60,000'],
              ['Lease term', '60 months'],
              ['Monthly amortization against rental income', '$1,000'],
              ['Monthly base rent billed', '$8,000']],
             ['Rental income recognized per month', '$7,000'])
    + '<p>The amortization is a non-cash adjustment; the tenant is still billed the full contractual rent.</p>'

    '<h2>4. Track it lease by lease</h2>'
    '<p>Keep a schedule for every lease with improvement spending: the amount, the classification and its reasoning, the start date, the '
    'amortization or depreciation period, and the balance each month. Tie the schedule to the fixed asset register and to the lease '
    'incentive balance on the balance sheet at every close.</p>'
    '<p>Reviewing the schedule at each close also catches costs left in construction in progress after the work has finished, which delays depreciation or amortization. Track committed but unpaid allowances separately as well, so they are visible to owners and to buyers in due diligence.</p>'

    '<div class="box"><strong>Watch for early terminations.</strong> If a lease ends early, any unamortized lease incentive and the '
    'remaining book value of landlord-owned improvements specific to that tenant need to be assessed. Often they are written off or '
    'their remaining life is shortened, and the effect can be material in the month the lease ends.</div>'

    '<h2>5. Keep the paperwork</h2>'
    '<p>Hold the lease clause, the work letter, contractor invoices, lien waivers and proof of payment together. Auditors, lenders and '
    'buyers in due diligence will ask for them, and the support for ownership decisions is hard to reconstruct years later.</p>'

    '<p>For commercial portfolios where improvements, straight-line rent and recoveries need consistent treatment, our '
    '<a class="ul" href="/industries/commercial-real-estate/">commercial real estate accounting team</a> keeps these schedules as part of the monthly close.</p>'
)

_ART = [
    (P_CLOSE, 'Calendar, cut-offs, reconciliations, review and reporting: the order of steps that gets a property close done on time, every month.', 6, _close,
     [P_CAM, P_YARDI, P_REP, ('/insights/month-end-close-checklist/', 'Property month-end close checklist')], None),
    (P_YARDI, 'The setup errors and skipped month-end steps that cause most problems in Yardi Breeze and Voyager, and the routine checks that prevent them.', 5, _yardi,
     [P_CLOSE, P_MULTI, P_CAM, P_OUT], 'Accounting treatment depends on your system configuration, reporting basis and facts'),
    (P_OUT, 'The signals that your property accounting has outgrown its current setup, and how to compare hiring, your property manager and an outsourced team.', 5, _out,
     [P_CLOSE, P_YARDI, P_MULTI, P_REP], 'The right arrangement depends on your portfolio, entities and reporting obligations'),
    (P_MULTI, 'Entity structure, a common chart of accounts, intercompany balances, shared cost allocation and consolidation for real estate portfolios.', 6, _multi,
     [P_CLOSE, P_REP, P_YARDI, P_OUT], 'Accounting and tax treatment depends on your entity structure, reporting basis and facts'),
    (P_REP, 'The monthly package owners expect, the items lenders typically require, and how to present variances and covenants clearly.', 5, _rep,
     [P_CLOSE, P_MULTI, P_CAM, P_TI], 'Reporting requirements depend on your loan documents, partnership agreements and facts'),
    (P_TI, 'Landlord-owned versus tenant-owned improvements, lease incentives under ASC 842, depreciation periods and early terminations.', 6, _ti,
     [P_CAM, P_CLOSE, P_REP, P_MULTI], None),
]

_SUM = {
    '/insights/yardi-breeze-bank-reconciliation/': 'Posting, deposits, cleared payments and review: a reconciliation that stays short every month.',
    '/insights/appfolio-owner-statement-checklist/': 'What to confirm before owner statements and distributions go out in AppFolio.',
    P_CAM: 'Pro-rata shares, gross-ups, caps and base years explained step by step.',
    P_CLOSE: 'The order of steps that gets a property close done on time every month.',
    P_YARDI: 'Setup errors and skipped steps behind most Yardi problems, and how to prevent them.',
    P_OUT: 'Signals your accounting has outgrown its setup, and how to compare the options.',
    P_MULTI: 'Entity structure, intercompany balances, allocations and consolidation.',
    P_REP: 'What a monthly package should contain, and what lenders typically ask for.',
    P_TI: 'Ownership, lease incentives under ASC 842, depreciation and early terminations.',
}


def _index():
    cards = ''.join('<article class="card scard"><span class="eyebrow">Guide</span><h3><a href="%s" style="color:inherit;text-decoration:none">%s</a></h3>'
                    '<p>%s</p><a class="lnk" href="%s">Read &rarr;</a></article>' % (h, t, _SUM[h], h) for h, t in INSIGHTS)
    samples = [('Sample', 'Sample monthly reporting package', 'Commentary, budget variance, rent roll and receivables in one package.', '/insights/sample-reporting-package/'),
               ('Sample', 'Sample CAM reconciliation statement', 'A tenant statement with exclusions, cap test and admin fee.', '/insights/sample-cam-reconciliation/'),
               ('Checklist', 'Month-end close checklist', 'Every step of a property-level close, grouped by phase.', '/insights/month-end-close-checklist/')]
    sc = ''.join('<article class="card scard"><span class="eyebrow">%s</span><h3><a href="%s" style="color:inherit;text-decoration:none">%s</a></h3>'
                 '<p>%s</p><a class="lnk" href="%s">View &rarr;</a></article>' % (eb, h, t, d, h) for eb, t, d, h in samples)
    b = hero([('Home', '/'), ('Insights', '')], 'Insights for real estate owners, operators and managers',
             'Practical guides to property accounting, CAM, multi-entity books and reporting, written by our accountants.', buttons=False)
    b += sec('<h2>Guides</h2><div class="cards idx">%s</div>' % cards)
    b += sec('<h2>Samples and checklists</h2><p class="intro">See the output before you talk to us.</p><div class="cards idx">%s</div>' % sc, 'bg-beige')
    return page('/insights/', 'Insights for real estate owners, operators and managers',
                'Practical guides to property accounting, CAM reconciliations, multi-entity accounting and real estate reporting, plus sample reports and a close checklist.',
                'insights', b)


_CHECK = [
    ('Before month-end', ['Close calendar for the month confirmed with owners of each step',
                          'Lease events for the month listed: new leases, renewals, amendments, rent steps, move-ins and move-outs',
                          'Recurring charges updated for every lease event',
                          'Payables cut-off date communicated to property managers and approvers']),
    ('Receivables', ['All receipts through month-end posted and deposited',
                     'Every receipt applied to the correct tenant and charge',
                     'Unapplied cash and tenant credits investigated',
                     'Late fees and lease-based charges posted per lease terms',
                     'Aged receivables reviewed, with notes on balances over 60 days',
                     'Write-off proposals sent for approval']),
    ('Payables and accruals', ['Approved invoices entered with correct property and GL account',
                               'Unbilled services and utilities accrued',
                               'Prior-month accruals reversed',
                               'Prepaid insurance and taxes amortized from the schedule',
                               'Management fees and allocations posted',
                               'Aged payables reviewed for duplicates and old items']),
    ('Bank and balance sheet reconciliations', ['Operating bank accounts reconciled',
                                                'Security deposit bank accounts reconciled',
                                                'Deposit liability tied to tenant ledgers',
                                                'Prepaid rent tied to tenant credits',
                                                'Escrow and reserve balances tied to lender statements',
                                                'Fixed asset and loan balances rolled forward',
                                                'Intercompany balances agreed between entities']),
    ('Commercial items (CAM estimates, straight-line)', ['CAM, tax and insurance estimates billed per current-year budget',
                                                         'Recoverable expenses coded to the correct pools',
                                                         'Straight-line rent adjustment posted, where reported',
                                                         'Lease incentive and tenant improvement amortization posted',
                                                         'Year-end CAM reconciliation timing checked against lease deadlines']),
    ('Review', ['Every reconciliation reviewed and signed off by someone other than the preparer',
                'Income statement compared with budget and prior month',
                'Variances above the agreed threshold explained',
                'Rent roll tied to tenant ledgers and the GL',
                'Review corrections posted']),
    ('Reporting and lock', ['Period locked in the accounting system',
                            'Reporting package prepared: income statement, balance sheet, budget variance, rent roll, aged receivables and payables',
                            'Variance commentary written',
                            'Package issued on the agreed date',
                            'Open items carried to next month&rsquo;s list']),
]


def _checklist():
    groups = ''.join('<h2>%s</h2>%s' % (h, dash(items, top=True)) for h, items in _CHECK)
    side = ('<div class="sc top"><h3>Want this run for you?</h3><p>Our team runs the close on a fixed calendar, with preparer and reviewer sign-off.</p>%s</div>'
            % btn('Book a consultation', CAL, 'navy'))
    side += _rel_list([('/insights/sample-reporting-package/', 'Sample monthly reporting package'),
                       ('/insights/sample-cam-reconciliation/', 'Sample CAM reconciliation statement'),
                       ('/solutions/outsourced-property-accounting/', 'Outsourced Property Accounting')], 'Related')
    intro = ('<p>Use this list to run a property-level close in the same order every month. Adapt the steps to your portfolio, system '
             'and reporting obligations. For the reasoning behind each phase, read <a class="ul" href="%s">how to structure a property-level '
             'month-end close</a>.</p>' % P_CLOSE)
    b = hero([('Home', '/'), ('Insights', '/insights/'), ('Month-end close checklist', '')], 'Property month-end close checklist',
             'The steps of a property-level close, grouped by phase, from lease events and receipts to review, period lock and reporting.', buttons=False)
    b += sec('<div class="art"><div class="prose">%s%s</div><aside class="side">%s</aside></div>' % (intro, groups, side))
    return page('/insights/month-end-close-checklist/', 'Property month-end close checklist',
                'A property-level month-end close checklist: receivables, payables and accruals, reconciliations, CAM and straight-line items, review, period lock and reporting.',
                'insights', b)


PAGES = [article(p, _TITLES[p], s, m, body, more, mid) for p, s, m, body, more, mid in _ART] + [_index(), _checklist()]
