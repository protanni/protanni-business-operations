# PROTANNI — Performance management & Weekly Business Review

**Version:** scenario exercise v1 | **Date:** 23 Dec 2026  
**Reporting basis:** fully synthetic observation window Jan–Jun 2026; last complete week 22–28 Jun; June monthly commercial snapshot. This is a proposed operating process for the pre-launch product, not an actual business review.

## Scorecard: comparison to illustrative planning benchmarks

Targets below are **unapproved scenario assumptions** included in the editable BI report to demonstrate variance and action management. The Phase 1 target policy remains unchanged: real operating targets require validated post-launch baselines. Variance = scenario result minus benchmark; a positive variance is adverse only for TTFV. Percent differences are percentage points (pp), not relative percent change.

| KPI | Scenario actual | Illustrative target | Variance | Status | Functional lead* | Investigation / proposed action |
|---|---:|---:|---:|---|---|---|
| Visitor → Signup | 26.67% (80/300) | 30% | −3.33 pp | Review gap | Growth | Break down qualified touch and converted touch counts by channel; test messaging/CTA before changing spend. |
| Onboarding completion | 82.50% (66/80) | 85% | −2.50 pp | Review gap | Product | Instrument onboarding step completion; investigate where setup ends without completion. |
| Activation | 63.75% (51/80) | 70% | −6.25 pp | Review gap | Product | Audit signup→Today first completion path; compare activated and non-activated cohort retention. |
| Median TTFV | 35 h | 24 h | +11 h (unfavorable) | Review gap | Product | Investigate first-value time distribution and slow cohorts; prototype a shorter first-action path. |
| D30 retention | 55.00% (44/80) | 60% | −5.00 pp | Review gap | Product | Separate activated/non-activated and cohort size; assess hypotheses on repeat value and routine usage. |
| Trial → Paid | 48.00% (12/25) | 50% | −2.00 pp | Review gap | Commercial | Review eligibility, trial end/maturity, value before conversion and cancellation reasons once instrumented. |

*The functional leads are proposed role labels; Founder / BizOps is currently the accountable coordinator, not a claim that there is a multi-person operating team. The BI scorecard rounds to one decimal for display. Status is direction-aware, not an empirically validated traffic-light threshold.*

## Context metrics (baseline required)

| KPI | Synthetic observation | Review interpretation |
|---|---:|---|
| Signups | 80, six-month cohort | Monitor acquisition volume and quality. |
| WCVU | 5 in last full week; peak 25 | Compare full weeks and cohort sizes; no approved numeric target. |
| D7 | 56.25% (45/80) | Early retention diagnostic. |
| June MRR / new MRR | $90 / $0 | Monthly snapshot vs flow; compare modeled drivers, not actual commercial achievement. |
| June paid / ARPU | 11 / $8.18 | Need validated pricing, revenue and plan mix post-launch. |
| Observed cancellation ratio | 8.33% (1/12) | Full-window measure; not monthly churn. |

## Proposed review workflow

| Cadence | Participants / accountable role | Inputs | Outputs |
|---|---|---|---|
| Weekly (45 min) | Founder/BizOps; relevant functional contributors as available | Closed Monday–Sunday week WCVU, WAU, acquisition and signup, activation cohort, D7 and mature cohort trends; open actions and source-quality flags | Agreed material variances, prioritized investigations, named owner and due date |
| Monthly (60 min) | Founder/BizOps + commercial/product responsibility | Closed monthly subscription snapshots, actual vs forecast once available, cohort retention and churn, impacts of actions | Updated assumptions, forecast variance bridge, resource decision or escalation |
| Quarterly (90 min) | Founder / strategic decision owner | KPI trends, experiment evidence, financial scenarios, risks, initiative progress | Priority/target revisions, investment decisions, next-quarter plan |

Before review: confirm source freshness/window, duplicates, unmapped keys, completeness of event/billing instrumentation and cohort eligibility. Flag missing data instead of treating blanks as zero. Export aggregate evidence only. Distinguish metric changes from changes in definition, cohort mix or data completeness.

During review: separate **observation → hypothesis → investigation → decision**. Record any target/definition change in the decision log with rationale. A significant gap is not proof of cause. Multiple gaps may reflect the same underlying issue, so avoid assigning duplicate initiatives.

## Illustrative action register (not decisions already implemented)

| ID | Priority | Observation / hypothesis | Investigation and proposed next action | Owner role / accountable | Due relative to first real WBR | Completion / follow-up |
|---|---|---|---|---|---|---|
| WBR-01 | P0 | Activation −6.25 pp; TTFV +11 h; slower first value may reflect setup friction | Verify event completeness and funnel by cohort; inspect time-to-value distribution; define one testable Today-path simplification | Product / Founder | +7 days | Reviewed baseline/denominators; documented experiment and success metric; compare activation and TTFV in subsequent mature cohorts |
| WBR-02 | P0 | D30 −5 pp; synthetic activation-retention difference suggests a repeat-value hypothesis | Compare mature cohorts and WCVU/WAU trajectories, control for channel and sample size; define retention hypothesis | Product / Founder | +14 days | Cohort analysis with sample sizes and follow-up window; experiment recommendation or reason to defer |
| WBR-03 | P1 | Visitor conversion −3.33 pp; channel performance differs | Validate attribution and landing-event schema; identify one messaging experiment; require channel costs before budget reallocation | Growth / Founder | +14 days | Instrumentable experiment with cost/quality guardrails and decision criterion |
| WBR-04 | P1 | 12 observed paid starts, June new MRR $0 | Confirm trial eligibility/maturity and billing-source mapping; prepare subscription roll-forward and commercial driver assumptions | Commercial / Founder | Next monthly review | Reconciled modeled MRR and scenario forecast; no live pricing claim |

Escalate immediately if data quality/privacy makes a KPI unreliable; suppress it from real performance reporting until resolved. At the next review, record actual evidence, action progress, decision and impacted metric. Keep all proposed actions clearly marked as scenario-only until real business review begins.

## Forecast handoff

The Week 4 forecast should use qualified visits → signup rate → activation → trial eligibility/start → mature trial-to-paid conversion, then a subscriber roll-forward, price/plan mix and explicit monthly churn. The normalized fixture ARPU and observed cancellation ratio are context for modeling mechanics only, not validated subscription prices or monthly churn. Forecast scenarios must document assumptions, sensitivities and resource constraints rather than extrapolating synthetic traction.

[Dashboard decision documentation](dashboard-documentation.md) · [Phase 1 KPI framework](../01-business-context/kpi-framework.md)
