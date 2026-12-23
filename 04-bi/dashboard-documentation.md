# PROTANNI — Dashboard decision documentation

**Version:** BI v0.2 | **Review date:** 23 Dec 2026  
**Data as of:** 30 Jun 2026, UTC | **Scope:** synthetic scenario only; no live data or validated operating targets.

## Management objective

Determine where the hypothetical value loop loses users, which cohorts and acquisition channels warrant investigation, and whether recurring revenue and retention support a sustainable subscription model. The report is built for a founder-led Weekly Business Review (WBR), with a monthly commercial review and a future quarterly business review.

## Report navigation and decision use

| Page | Decision question | Measures and grain | Interpretation / decision |
|---|---|---|---|
| Executive Overview | Is the product delivering core value and building a recurring base? | Last complete-week WCVU; activation; D30; June MRR and active paid subscribers; full-window funnel and weekly WAU/WCVU; monthly revenue | Start with core value, then examine acquisition, activation, engagement and monetization. Do not equate registrations with value. |
| Acquisition & Activation | Which channels bring signups that reach first value; where is first-value friction? | Qualified touch count and converted touch rate by channel; onboarding and activation by signup cohort; median elapsed TTFV | Review message/CTA quality and onboarding friction. Compare channel conversion with downstream activation and denominators before changing spend. |
| Engagement & Retention | Are users returning and repeatedly completing meaningful actions? | D7 and D30 mature signup cohorts, routine and AI adoption among activated users, weekly WAU/WCVU and core days per WCVU | Investigate recurring value, first-value experience and retention by cohort; associations cannot establish causation. |
| Revenue & Conversion | Is the trial becoming paid recurring revenue, and what drives growth? | Paid starts/observed trials; June recurring subscriber and MRR snapshot, normalized ARPU, observed cancellation ratio, monthly series and plan mix | Separate revenue stock from new MRR flow; investigate new paid inflow and retention, not pricing changes based on synthetic revenue. |
| Performance Review | How would leadership manage performance against a plan? | Full-window scenario actual vs illustrative benchmark, signed variance, direction-aware review status, functional owner, proposed review action, current-period WCVU and MRR | Prioritize investigations, agree a responsible owner and due date, and follow up on the next review. Refer to [Performance Management](performance-management.md). |

## Definitions and denominator policy

| KPI | Calculation in this fixture | Time scope |
|---|---|---|
| Qualified Visits | Count qualified acquisition-touch records (not deduplicated people) | Touch date |
| Visitor → Signup | Converted touches / qualified visits | Touch date; keep non-converted touches |
| Onboarding Completion | Onboarded signup users / signups | Signup cohort; signup proxy for onboarding starts |
| Activation | Onboarded signup users with a qualifying Today task/routine completion / signups | Signup cohort; observed first value, not separately enforced creation-sequence instrumentation |
| Median TTFV | Median hours from signup to earliest qualifying Today completion among activated users | Signup cohort |
| WAU / WCVU | Distinct users with non-onboarding event / qualifying Today task or routine completion | Monday–Sunday week |
| Core Value Days | Distinct user-date pairs / sum of weekly distinct WCVU | Weekly trend; denominator is user-weeks across weeks |
| Routine / AI adoption | Activated users with a routine record / with an AI-surface event, respectively, divided by activated users | Signup cohort; proxies for fixture rather than production feature analytics |
| D7 / D30 | Users with non-onboarding event on signup-relative days 7–13 / 30–36 divided by eligible mature signup cohort | Signup cohort, censor incomplete follow-up |
| Trial to Paid | Observed paid-start users / observed trial users | Full observed signup cohort, not mature-ended-trial conversion |
| Active Paid / MRR | Distinct active paid users / sum USD-normalized MRR for latest month in context | Monthly snapshot, not summed across months |
| New MRR | Normalized value from paid starts marked new in latest selected month | Monthly flow |
| ARPU | MRR / active paid subscribers | Monthly snapshot |
| Observed Churn | Paid-start users with a recorded cancellation / all observed paid-start users | Full observation window; not monthly churn |

Metric definitions match the Phase 1 SQL pack's analytical fixture. Any differences from the intended production KPI framework are documented above and must be reconciled in real instrumentation. See the [model and metric logic](model-and-metrics.md) for relationships and DAX implementation.

## Synthetic readout

- Funnel: 300 qualified touches → 80 signups (26.67%) → 66 onboarded (82.5% of signups) → 51 activated (63.75% of signups). There are 25 observed trial starts and 12 paid starts (48.0% trial-to-paid). Touch-grain counts and user-grain counts are not an event-by-event individual funnel. The median time to first value among activated users is 35 hours.
- North Star: 5 WCVU in the last full week (22–28 Jun), versus a fixture peak of 25. Check signup cohort volumes, WAU versus WCVU and completion depth before attributing the difference to habit abandonment. The final partial week of 29–30 Jun is not a comparable week.
- Acquisition: search has 18/50 converted touches (36%); direct has 10/13 activated signups (76.9%); paid social has 6/12 activated signups (50%). Do not reallocate budget without costs, sufficient samples, uncertainty estimates and real downstream outcomes.
- Retention: D7 is 45/80 (56.25%); D30 is 44/80 (55%). Activated signup users show D30 of 42/51 (82.35%) versus 2/29 (6.90%) for non-activated users. This is a strong synthetic association, not evidence that activation interventions cause retention.
- Market: the International modeled segment has 20/27 activated (74.1%) and 17/27 D30 retained (63.0%); Brazil has 31/53 activated (58.5%) and 27/53 retained (50.9%). The segment is modeled, not inferred from language; use it only to demonstrate comparative analysis.
- Revenue: modeled MRR grew from $18 in January to $99 in April, declined to $90 in May and remained $90 in June with zero new MRR in both months. June has 11 active paid users and ARPU $8.18; cumulative observed cancellation is 1/12 (8.33%). These are fictional model inputs/outcomes, not actual financial records or defensible monthly churn.

## Decisions and next steps

The scenario suggests investigating first value and repeat usage before spending more to acquire or monetize users. Create testable hypotheses, rather than declaring root causes from the data. Use the [WBR scorecard](performance-management.md) to record follow-up, and carry the funnel driver definitions into Week 4. Forecast drivers must be explicitly hypothetical; the fixture is not a pre-launch financial baseline.

## Usability, governance and limitations

- Each page has local Market and Channel slicers; segmented results share illustrative targets for demonstration, not region-specific goals. Cross-chart highlighting is disabled to avoid misleading comparisons across date roles and fixed-period cards.
- Report uses a shared date dimension, active date relationships by fact grain and snapshot-aware DAX. Check empty categories separately; no fabricated data is added to fill them.
- No live data, private endpoints, PII or production source code are included. Attribution, product events and monetary normalization are modeled sources, pending approved real-data instrumentation.
- The owner confirmed successful Desktop opening, visual inspection, refresh and initial headline check; complete DAX-query and slicer UAT and actual screenshots remain to be captured. See [validation](desktop-validation.md).
