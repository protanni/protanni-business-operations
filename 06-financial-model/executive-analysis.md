# Executive Analysis and Budget Review

## Management decision

The [business case](business-case.md) compares three hypothetical demand/resource plans and a same-demand hiring counterfactual. Base demand produces an estimated annual operating result of $2,582 before founder compensation, taxes and financing. Adding 0.5 paid FTE in H2 costs $7,500 and changes that result to a $4,918 loss with no assumed productivity benefit. This is a cost-only sensitivity, not a claim about actual hiring ROI. An illustrative $5,000 opening cash amount supports the modeled floor in each default case; Base with zero opening cash requires $1,250 to maintain the illustrative $1,000 floor. Defer irreversible commitments pending validated demand, cost and cash evidence.

## Budget-to-actual control

[Operating budget review](operating-budget.xlsx) is a separate, blank actual-entry template. Baseline cells are fixed values copied from the original Base case of [Operating Model](operating-model.xlsx) (blob `50e5882461cb8035e6fb71934d5a20846f748137`, snapshot dated 23 Dec 2026). It is **not an approved budget**. Do not refresh it by switching the live model's scenario: reforecast separately and keep the original approved baseline, version and date when available.

| Monthly metric | Actual source to validate before use | Favorable variance |
|---|---|---|
| Subscription revenue | Closed-month revenue schedule on comparable recognition basis | Actual minus budget |
| Direct service and billing costs | Validated vendor and processor expenses | Budget minus actual |
| Operating expenses | Expense ledger with the model's acquisition, tools, infrastructure, contractor and staffing scope | Budget minus actual |
| Operating result | Revenue less the two cost components; calculated only when all three are reported | Actual minus budget |
| Gross cash collections | Billing receipts reconciled to cash | Actual minus budget |
| Cash expenses | Reconciled operating payments | Budget minus actual |
| Closing cash before new financing | Cash reconciliation adjusted to exclude financing on the modeled basis | Actual minus budget; investigate timing/scope |

Actual expenses use positive amounts. Percentage variance = favorable absolute variance / absolute budget when defined. A zero budget makes percentage variance unavailable, not zero. Missing actuals remain unreported; numeric zero is a valid observation. Matched period totals for flows compare only periods with that metric reported; monthly closing cash is a stock and is not summed. Source coverage is displayed per metric, so different rows may cover different months. Never compare such totals as if they were a complete period.

At monthly close, validate data coverage and basis, record variance reason, proposed action, accountable owner and review date in the WBR/action register. Update future forecast drivers based on evidence rather than overwriting the original plan. Real financial actuals belong in a private copy only. Publish the blank template or explicitly synthetic examples.

### Verification

Reopened the exported budget review and tested reported zero versus absent actual, partial inputs, expense variance direction, matched-period aggregation and restoration to blank inputs. Automated formula, XLSX worksheet order and style checks passed. Desktop Excel acceptance remains outstanding.
