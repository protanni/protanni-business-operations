# Operating Model Methodology

## Scope and financial basis

January–December 2027, USD, illustrative expected values. The previous commercial forecast (draft [PR #2](https://github.com/protanni/protanni-business-operations/pull/2), workbook blob `5d883bf8437ac858c1476486cdadc71730dab9dc`) supplies the exact nine monthly commercial inputs for all three cases. Its synthetic pre-launch assumptions are reproduced inside this workbook; the two files do not automatically synchronize. The zero opening subscriber balance and one-month trial cohort conversion lag are preserved. Annual plans have no renewals or cancellations within the horizon. Annual price is normalized over 12 months for MRR; repricing is modeled across the entire active base.

All non-revenue assumptions below are hypothetical planning choices, not market quotes or actual operating costs. No debt, interest, tax, capital expenditure, refunds, discounts, VAT, FX, grants, or equity proceeds are modeled. Founder labor is not expensed, so operating result is not economic profit or a full accounting P&L. No balance sheet or audited revenue recognition is claimed. An estimated mid-month subscription revenue schedule is intentionally separate from cash collections.

## Cost and resource assumptions

| Monthly driver | Downside | Base | Upside |
|---|---:|---:|---:|
| Share of qualified visits attributed to paid acquisition | 20% | 25% | 40% |
| Cost per paid qualified visit | $0.75 | $0.60 | $0.65 |
| Variable service cost per trial start | $0.25 | $0.25 | $0.25 |
| Variable service cost per average paid subscriber-month | $0.90 | $0.90 | $0.90 |
| Payment fee on gross cash collections | 3.5% | 3.5% | 3.5% |
| Fee per payment transaction | $0.30 | $0.30 | $0.30 |
| Fixed infrastructure | $50 | $75 | $125 |
| Tools and administration | $50 | $90 | $150 |
| Contractor hours (Jan–Mar / Apr–Jun / Jul–Dec) | 0 / 0 / 0 | 0 / 12 / 16 | 12 / 24 / 40 |
| Contractor hourly cost | $25 | $25 | $30 |
| Paid FTE (Jan–Jun / Jul–Dec; excludes founder) | 0 / 0 | 0 / 0 | 0 / 0.5 |
| Fully loaded monthly cost per paid FTE | $2,500 | $2,500 | $2,500 |

Common across cases: $5,000 opening cash, $1,000 minimum cash floor. These are arbitrary exercise inputs, not the founder's personal or business funds. All selected monthly drivers are individually editable, and the initial cash/floor inputs can be changed independently of the case. FTE is paid, costed capacity, not a headcount or an actual hiring commitment. The Base contractor schedule represents bounded support without a permanent hire.

## Operating schedules

1. **Revenue:** exact case inputs copied from the preceding workbook, identical subscriber and MRR roll-forwards, and normalized mid-month estimated subscription revenue. Expected user counts can be fractional.
2. **Cash collections:** monthly closing subscribers × current monthly price, plus new annual subscriptions × full annual price. Monthly churn is assumed to occur before that month's billing; paid starts are billed in full during their conversion month. Annual cash is collected upfront. This is a simplified billing convention, with no collection delays, refunds or failed payments.
3. **Direct costs:** cash-collection percentage fee + payment transaction count × fixed transaction fee, trial starts × cost per start, and average opening/closing paid subscribers × paid service cost. Processor expense follows modeled cash collections; gross profit subtracts these direct costs from estimated subscription revenue.
4. **Operating expenses:** paid qualified visits × cost per visit, fixed infrastructure, tools/admin, contractor hours × hourly cost, and paid FTE × loaded cost. Staff and contractor expenses are separate. Operating result = gross profit – operating expense.
5. **Cash:** opening cash + gross collections – all modeled expenses = closing cash before financing. Expenses settle in the month incurred. Annual fees raise early cash receipts without inflating MRR or recognized revenue. Funding gap = maximum of zero and floor less lowest opening/month-end cash. This is a modeled one-time top-up sufficient for the monthly path at its current assumptions, not a borrowing requirement or approved raise. The months-before-breach metric counts complete months before the first balance below floor, with zero if opening cash is below floor and 12 if there is no breach in the horizon. Intramonth liquidity is not assessed. The first profitable month requires a positive monthly operating result, not cumulative profitability.
6. **Unit economics:** spend-only blended CAC uses prior-month paid acquisition spend / current paid starts from the prior trial cohort (annual numerator excludes December spend). It is blended across all starts and excludes salaries, tools and organic acquisition costs, rather than a true paid-channel CAC. Monthly-plan contribution proxy = monthly price less payment fees on one monthly payment and variable paid servicing; LTV proxy = that amount / monthly-plan churn when positive. Indicative payback uses blended CAC and monthly-plan contribution, so it is only a directional cross-mix benchmark, not a measured cohort payback. December unit contribution and LTV are snapshots, and no LTV:CAC ratio is asserted across incompatible cohorts. Trial costs, fixed costs and annual-plan retention are excluded from this monthly-plan LTV proxy.

## Quality assurance

Test each case against the preceding forecast for revenue, MRR and closing paid subscribers; independently reconstruct acquisition, collections, expenses, cash, funding, CAC and LTV. Check monthly and full-year subscriber, MRR, expense and cash balance differences. Blank selected driver should flag input needed; a blank inactive input should not affect the current case. Zero contractor hours are valid and reduce cash expense and operating expense. Out-of-bounds payment fee should flag the selected input. Opening cash below the floor should show a funding gap immediately.

Manual desktop Excel review of the dropdown, chart, input edits and saved document is pending. The model is not approved for spending or hiring.
