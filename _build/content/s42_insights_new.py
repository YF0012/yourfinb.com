from lib import *
from content.s41_insights_more import article, _ul, _table

P_BANK = '/insights/yardi-breeze-bank-reconciliation/'
P_OWN = '/insights/appfolio-owner-statement-checklist/'
P_CLOSE = '/insights/property-level-month-end-close/'
P_YARDI = '/insights/common-yardi-accounting-mistakes/'
P_OUT = '/insights/when-to-outsource-property-accounting/'
P_REP = '/insights/cre-financial-reporting-owners-lenders/'
CHK = ('/insights/month-end-close-checklist/', 'Property month-end close checklist')

_bank = (
    '<p>A bank reconciliation proves that the cash in your Yardi Breeze books matches the cash in the bank. It is the first check an owner, lender or auditor '
    'will ask about, and it is the step most often left until "next month". In Breeze the reconciliation itself only takes a few minutes. '
    'What takes time is the clean-up when receipts, deposits and payments were not posted the way the bank recorded them. '
    'This guide sets out the order of steps that keeps the reconciliation short every month.</p>'

    '<h2>1. Get everything posted before you start</h2>'
    '<p>Reconcile only after the month&rsquo;s activity is in the system. Before you open the reconciliation, check that:</p>'
    + _ul(['all tenant receipts for the month are posted and included in a deposit;',
           'every payable paid during the month, by check or ACH, is recorded against the right bank account;',
           'bank fees, interest, loan drafts and transfers between accounts are entered;',
           'returned payments (NSF) from the bank statement have been reversed on the tenant ledger;',
           'you have the bank statement for the full month, with the closing balance.']) +

    '<h2>2. Match deposits the way the bank shows them</h2>'
    '<p>Most differences come from deposits. Breeze groups receipts into a deposit, and that deposit should equal one line on the bank statement. '
    'If the bank shows a single deposit of $8,450 and Breeze shows two deposits of $5,000 and $3,450, they will not match automatically, and the reconciliation '
    'starts to carry items it should not.</p>'
    + _ul(['Group receipts into deposits on the day they actually go to the bank.',
           'Keep online payments, which the bank usually settles in separate batches, apart from checks and money orders.',
           'If a deposit was recorded with the wrong total, correct the deposit rather than adding a journal entry to force the balance.']) +

    '<h2>3. Clear checks and electronic payments</h2>'
    '<p>Mark each check and ACH payment that appears on the statement as cleared. Look carefully at anything that does not appear:</p>'
    + _ul(['<strong>Outstanding checks:</strong> normal at month end, but anything older than 90 days should be followed up with the vendor and either reissued or voided.',
           '<strong>Duplicates:</strong> a payment entered twice, once by hand and once from a payment run, shows up as an extra outstanding item.',
           '<strong>Wrong account:</strong> a payment recorded against the operating account but drawn on another account never clears.']) +

    '<h2>4. Record what the bank did that the books do not know about</h2>'
    '<p>Bank service charges, interest earned, automatic loan payments and wire fees often appear only on the statement. Enter them as transactions in Breeze '
    'with the correct property and account, rather than leaving them as reconciling items.</p>'

    '<h2>5. Reconcile security deposit and reserve accounts separately</h2>'
    '<p>If you hold tenant security deposits or reserves in separate bank accounts, reconcile each one every month. Then compare the bank balance with the '
    'deposit liability shown on the tenant ledgers. A gap between the two is a warning sign that deposits were refunded, applied or transferred without the matching entries.</p>'

    '<h2>6. Review and sign off</h2>'
    '<p>When the difference is zero, have a second person review the reconciliation before the month is closed. A short review catches the common problems:</p>'
    + _table(['Check', 'What to look for'],
             [['Outstanding deposits', 'Should normally clear within a few business days. Anything older needs explaining.'],
              ['Outstanding checks over 90 days', 'Follow up with the vendor; reissue or void.'],
              ['Manual adjustments', 'Any journal entry used to balance the account needs support.'],
              ['Ending balance', 'Must agree to the bank statement and to the balance sheet.']], num=False) +
    '<p>Save the bank statement and the reconciliation report together for each month. When an owner, lender or auditor asks, you will have the support ready.</p>'

    '<h2>Common reasons a Breeze reconciliation will not balance</h2>'
    + _ul(['A receipt posted to the wrong bank account or the wrong month.',
           'A deposit split differently from the way the bank recorded it.',
           'A voided check that was never reversed, or reversed in the wrong period.',
           'A prior month that was changed after it was reconciled.',
           'An opening balance that was never reconciled when the property was set up.']) +
    '<p>If the account has been unreconciled for several months, work forward one month at a time from the last reconciled statement. '
    'Trying to reconcile everything at once usually hides the real errors.</p>'
)

_own = (
    '<p>Owner statements are the report your clients actually read. When a statement is wrong, the owner loses confidence in everything else you send. '
    'In AppFolio, most statement errors are not caused by the software. They come from running statements and distributions before the month&rsquo;s activity '
    'is complete. This checklist sets out what to confirm before statements go out.</p>'

    '<h2>1. Receipts and deposits</h2>'
    + _ul(['All rent and other receipts for the period are posted to the right property and unit.',
           'Receipts are deposited, and deposits match the bank.',
           'Returned payments (NSF) are reversed and the late or NSF fees are charged according to the lease.',
           'Prepaid rent is identified, so it is not treated as cash available for this month&rsquo;s distribution.']) +

    '<h2>2. Bills and payables</h2>'
    + _ul(['Every vendor invoice for work done in the period is entered against the correct property.',
           'Recurring bills such as utilities, landscaping and insurance are entered for the month.',
           'Repair costs that need owner approval have that approval on file.',
           'Bills are not entered twice from different sources, for example an emailed invoice and a vendor portal.']) +

    '<h2>3. Management and leasing fees</h2>'
    + _ul(['Management fees are calculated on the basis set out in the management agreement, for example collected rent rather than billed rent.',
           'Leasing, renewal and other fees are charged only where the agreement allows them.',
           'Fee changes agreed with an owner are reflected in the property setup before statements are run.']) +

    '<h2>4. Reserves, deposits and contributions</h2>'
    + _ul(['The required operating reserve for each property is held back before the distribution.',
           'Tenant security deposits are held as a liability and never distributed to the owner.',
           'Owner contributions received during the month are recorded so the owner&rsquo;s balance is right.',
           'Properties with negative cash are flagged for an owner contribution request instead of a distribution.']) +

    '<h2>5. Reconcile before you distribute</h2>'
    '<p>Complete the bank reconciliation for each trust or operating account before running distributions. In a trust account, compare three numbers: '
    'the bank balance, the balance in the books, and the total of owner and tenant balances. If the three do not agree, find the difference before money goes out.</p>'

    '<h2>6. Review the statements themselves</h2>'
    + _table(['Check', 'Why it matters'],
             [['Beginning balance equals last month&rsquo;s ending balance', 'Catches changes made to a closed period.'],
              ['Large or unusual expenses', 'Make sure they belong to this property and this owner.'],
              ['Distribution amount', 'Cash available minus reserves, bills due and prepaid rent.'],
              ['Comments for the owner', 'A short note on vacancies, large repairs or late payments saves follow-up emails.']], num=False) +

    '<h2>7. Send, pay and keep a record</h2>'
    '<p>Send statements and distributions on the same day each month, so owners know when to expect them. Keep the statement, the bank reconciliation and any '
    'approvals together. At year end, the same records support the owner&rsquo;s 1099 information and tax package.</p>'

    '<h2>A simple monthly order</h2>'
    + _ul(['<strong>Days 1&ndash;3:</strong> post remaining receipts and bills, reverse NSF payments.',
           '<strong>Days 3&ndash;5:</strong> reconcile bank and trust accounts.',
           '<strong>Days 5&ndash;7:</strong> calculate fees and reserves, review statements.',
           '<strong>Day 8&ndash;10:</strong> send statements and pay distributions.']) +
    '<p>The exact days depend on your portfolio and management agreements. What matters is that the order is the same every month and that someone other than the preparer reviews the statements.</p>'
)

PAGES = [
    article(P_BANK, 'Yardi Breeze bank reconciliation: a step-by-step guide',
            'The order of steps that keeps a Yardi Breeze bank reconciliation short every month: posting, deposits, cleared payments, bank-only items, deposit accounts and review.',
            6, _bank, [P_YARDI, P_CLOSE, P_OWN, CHK], 'Your setup, bank arrangements and state rules affect the details'),
    article(P_OWN, 'AppFolio owner statement checklist: what to check before statements go out',
            'Receipts, bills, fees, reserves, trust reconciliation and statement review: a checklist for property managers running owner statements and distributions in AppFolio.',
            6, _own, [P_CLOSE, P_BANK, P_OUT, P_REP], 'Management agreements, trust account rules and state requirements vary'),
]
