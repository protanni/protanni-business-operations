# Commercial Revenue Forecast — Week 4

## Purpose and status

This is a driver-based, editable 12-month subscription revenue scenario model for the PROTANNI Business Operations portfolio. It is a synthetic pre-launch planning exercise, not the live PROTANNI product's financial projection, approved budget, or valuation. The forecast period (January–December 2027), pricing and demand assumptions are illustrative choices.

Open [revenue-forecast.xlsx](revenue-forecast.xlsx) in Excel. On **Summary**, select Base, Downside or Upside in cell C5. Edit only the blue-text/yellow-fill assumptions on **Assumptions**; all months are individually editable. Review the input status and reconciliation checks before using an output. On **Forecast review**, populate closed-month actuals only after measurement is validated. The selected case is dynamic, not a locked budget; preserve an approved dated baseline separately for formal performance management.

## Source and calibration

The immutable reference is the Phase 1 synthetic [SQL fixture](../02-data/synthetic-dataset/synthetic_dataset.sql), blob `9026b05b5613061f4e356aa396ad87d12ad37837`. Its January–June 2026 activity is not genuine customer or financial history: 300 qualified visits, 80 signups, 51 activated signups, 25 trials, 12 paid starts, 1 observed cancellation, 11 closing paid subscribers and USD 90 closing June MRR. The resulting observed trial-to-paid ratio is 48%; the 1/12 cancellation ratio is not monthly churn. Fixture MRR implies USD 9/month for monthly plans and USD 6/month normalized for annual plans (USD 72/year modeled price, not a price decision). These benchmark values are recorded on Source. The Phase 2 BI benchmark is maintained in the separate BI checkpoint, draft PR #1.

## Case drivers

| Driver | Downside | Base | Upside |
|---|---:|---:|---:|
| January qualified visits | 250 | 500 | 1,000 |
| Illustrative monthly visit growth* | 5% | 12% | 15% |
| Visit-to-signup | 20% | 26% | 32% |
| Signup activation | 50% | 65% | 75% |
| Trial starts / activated users | 30% | 45% | 55% |
| Trial cohort to paid | 35% | 48% | 55% |
| Monthly-plan churn | 9% | 5% | 3% |
| Annual-plan mix of paid starts | 35% | 25% | 20% |
| Monthly price (USD/month) | 9 | 9 | 9 |
| Annual price (USD/year) | 72 | 72 | 72 |

*Default monthly visits are rounded from initial visits × (1 + growth)^month-index. The forecast consumes editable monthly visit counts rather than hard-coding a growth formula. The scenario assumptions reflect plausible stress directions, not estimated probability distributions or measured acquisition capacity.

## Calculation method

- Funnel: visits × signup rate × activation rate × trial-start rate. Paid starts in month t use month t−1's trial cohort and conversion rate. December trials are outside the current paid-start horizon; opening trial and paid subscriber balances are zero.
- Split paid starts by plan mix. Monthly opening subscribers churn at the selected monthly rate; new monthly paid starts are not exposed to churn until later months. Annual subscriptions remain active for this horizon; no annual cancellations, refunds or renewals are modeled. Counts are expected values and can be fractional.
- Normalize annual price over 12 months. Closing MRR = opening MRR + repricing of opening subscribers + new MRR − churned MRR. This simplification applies edited prices to the entire active plan base, rather than distinct price cohorts.
- ARR run-rate = December MRR × 12, not full-year recognized revenue. Closing ARPU = MRR / closing active paid. Estimated subscription revenue = average of repriced opening MRR and closing MRR each month (a mid-month timing approximation), summed over the year. It is not cash collected, GAAP/IFRS revenue, profit or a billing ledger. There are no costs, channels, CAC, taxes, discounts, foreign exchange or deferred-revenue calculations in this model.
- The Summary uses links to one Forecast schedule. Assumptions displays the nine active monthly driver rows selected from the three cases. Invalid or missing selected inputs are flagged; do not interpret outputs until all drivers are ready.
- Forecast review accepts numeric actuals, including a real zero. Absolute variance is actual minus selected forecast; percentage variance is that difference divided by forecast when defined. An unreported month is not a zero observation.

## Reconciled scenario snapshot

These are static, rounded outputs under the original assumptions. To reproduce them or explore changes, switch the case selector in Excel.

| Output | Downside | Base | Upside |
|---|---:|---:|---:|
| FY qualified visits | 3,980 | 12,066 | 29,001 |
| FY expected new paid starts | 37.3 | 377.0 | 1,767.7 |
| December expected active paid | 29.6 | 328.5 | 1,623.9 |
| December MRR (USD) | 227 | 2,674 | 13,555 |
| December ARR run-rate (USD) | 2,725 | 32,090 | 162,654 |
| FY estimated subscription revenue (USD) | 1,239 | 12,257 | 57,679 |

## Quality assurance and decision handoff

The model was tested across all three cases against an independent monthly roll-forward calculation, including subscriber balances, plan split, cohort lag, MRR and annual revenue. The exported workbook was reopened and recalculated. Missing selected inputs, a missing nonselected input, legitimate zero visits, a late-month visit edit, and actual zero versus unreported actuals were tested. The Checks worksheet shows monthly and annual balance differences, expected to equal zero within 0.000001. Manual Excel desktop review of the dropdown, chart, edit behavior and reported-month layout remains pending.

Before converting scenarios into an operating plan, validate traffic capacity, observed conversion with matured cohorts, plan-level churn and pricing. Use measured results to revise assumptions monthly. The next operating-model work should add acquisition costs, fixed/variable costs, cash timing and unit economics; none are implied by this forecast.
