# PROTANNI BI — Model and decision methodology

**Source:** Data Foundation v1.0 synthetic dataset, Git blob `9026b05b5613061f4e356aa396ad87d12ad37837`. Observation window: 2026-01-01 through 2026-06-30 UTC. Data and benchmark targets are demonstrative, not operating performance.

## Data preparation

The 12 CSV sources are represented as non-loaded `stg_*` Power Query expressions. Every expression decodes the frozen CSV bytes, promotes header rows, explicitly converts each column type, preserves nulls and normalizes ISO timestamps to UTC before removing the timezone wrapper. This has no absolute paths or external data source. The raw CSV copies are provided only for source audit and reproducibility.

`Dim User` uses a left outer merge from users to profiles and first converted-touch attribution. `Fact Signup` keeps one row per user and computes observed outcome flags from nested event, routine and subscription joins. The separate date, market, channel and plan dimensions are conformed. `Fact Routine Item Checkin` receives the check-in date by merging the source routine check-in key; it does not discard incomplete items. Product event JSON properties are not exposed in the reporting layer.

## Model map

| Table | Grain / purpose | Active date role |
|---|---|---|
| Dim Date | 181 days, Monday week start and month | — |
| Dim Market | Modelled distinct markets | — |
| Dim Channel | Acquisition channel; includes an Unattributed member | — |
| Dim User | One signed-up user, locale/market/channel | — |
| Dim Plan | One modeled subscription plan | — |
| Fact Signup | One signup with event-derived cohort outcomes | Signup date |
| Fact Acquisition | One qualified/unqualified acquisition touch; no-user records preserved | Touch date |
| Fact Product Event | One modeled product event with core/active flags | Event date |
| Fact Task | One task; snapshot status and historical dates | Completion date; creation date inactive |
| Fact Routine | One modeled routine | Creation date |
| Fact Routine Item | One modeled routine item | Creation date |
| Fact Routine Checkin | One routine check-in | Check-in date |
| Fact Routine Item Checkin | One item check-in; includes missed items | Parent check-in date |
| Fact Subscription | One subscription, with trial/paid/cancel timestamps | Trial start date |
| Fact Revenue | One subscription × revenue month | Month start |
| Funnel Stage | Disconnected presentation dimension | — |
| KPI Benchmark | Disconnected illustrative target and owner table | — |
| Business Metrics | Hidden placeholder with explicit DAX | — |

### Filter directions

The model is star-like with a small snowflake: Market → User, Channel → User; User → user-based facts. Market and Channel also directly filter Fact Acquisition because 220 of its touches have no user key. Fact Acquisition does not have a relationship to Dim User, so no anonymous touch is lost. Date filters facts independently based on the grain listed above. Plan filters Subscription and Revenue only. No fact-to-fact relationships or bidirectional filtering are used. The task creation date is an inactive relationship for later `USERELATIONSHIP`-based reporting. Due dates and scheduled trial/period boundaries remain descriptive fields and may extend beyond the observed window.

## Metric logic

| Metric | Definition / caveat |
|---|---|
| Visitor to signup | Converted acquisition touches ÷ qualified touches (touch date and channel). |
| Signup, onboarding, activation | Signup cohort counts. Activation = completed onboarding + at least one task/routine completion through Today; time to value = earliest qualifying completion minus signup. |
| WAU | Weekly distinct users with at least one event other than onboarding completion, matching Phase 1's synthetic definition. |
| WCVU (North Star) | Weekly distinct users with at least one task/routine completed through Today. Last full week spans 22–28 Jun; 29–30 Jun is incomplete and is included only as a partial-week trend. |
| Core value days per WCVU | Distinct qualifying user-date pairs / sum of weekly distinct core-value users. |
| Routine and AI adoption | Routine existence or AI-surface event among activated users. These are cohort observations, not causal effects. |
| D7 / D30 retention | At least one non-onboarding event at days 7–13 / 30–36 after signup. Denominator includes only users for whom follow-up is observable through the end of the relevant window. |
| Trial start and trial→paid | Observed trial/paid-start flags by signup cohort; trial-to-paid denominator models all observed trial users, not only mature trials. |
| MRR / New MRR / ARPU | USD-normalized modeled value; active paid subscribers per month. Snapshot measures use maximum calendar month in the current context rather than summing snapshots across time. |
| Observed churn | Paid users with observed cancellation ÷ all paid users in the full observation window; this is not monthly logo churn. |
| Full-window funnel | Qualified touches, signups, onboarding, activation, trials and paid starts. Touch rows precede user-grain cohort stages; this is not event-level funnel attribution. |

The `KPI Benchmark` table contains illustrative planning values selected for the dashboard exercise (visitor conversion 30%, onboarding 85%, activation 70%, median TTFV 24h, D30 60%, trial-to-paid 50%). These are deliberately **not approved operating targets**. They demonstrate benchmark variance, direction, owner, and proposed corrective-action logic while respecting the Phase 1 policy that real targets require post-launch validation. Rates show percentage-point differences; time-to-value variance is hours and lower is better. Segment slicers apply the same illustrative benchmark for comparison, not market-specific approved targets.

## Business review cadence

- Weekly: active/core-value users, activation and retention by cohort; investigate slow first-value tails before optimizing trial monetization.
- Monthly: subscription snapshots, plan mix, MRR and ARPU; diagnose churn separately from revenue mix.
- WBR: compare scenario to hypothetical benchmarks, assign owner and investigation, record decision and due date after actual review.
- Production readiness: acquisition attribution, durable product-event instrumentation, billing normalization and privacy-controlled analytics access still require implementation/validation. Never swap in production data without an approved security and instrumentation review.

## Known limitations and acceptance gate

The deliverable is an editable v0.2 project. The project owner confirmed successful opening, visual inspection, refresh, and an initial headline metric check in Desktop on 23 Dec 2026. It is not a fully signed-off report or a completed PL-300 credential. All JSON files parse and the project/link/page metadata files were checked against Microsoft JSON schemas; visual bindings, data fingerprints, layout bounds, relation references and metric benchmarks were checked locally. The complete Power BI report/visual schema and native M/DAX runtime were not available in this environment. The user-reported smoke test is recorded in [desktop-validation.md](desktop-validation.md); full DAX-query results, segment/slicer checks, and actual screenshot evidence are still pending.
