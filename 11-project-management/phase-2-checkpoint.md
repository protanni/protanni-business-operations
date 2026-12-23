# Phase 2 Consolidated Checkpoint

**Checkpoint date:** 23 December 2026. **Status:** delivery and QA in progress; not a completed release. Original sprint dates are retained in the tracker, not reset.

The consolidated branch collects the three earlier draft checkpoints: [BI #1](https://github.com/protanni/protanni-business-operations/pull/1), [forecast #2](https://github.com/protanni/protanni-business-operations/pull/2), [financial model #3](https://github.com/protanni/protanni-business-operations/pull/3), and the additional budget review. No production data or real business balances are included. No Power BI Service deployment is required for this portfolio's Desktop checkpoint; the sponsor deferred that step because account access was unavailable. The final homepage release and main merge remain pending.

| Sprint task | Checkpoint evidence | Acceptance remaining |
|---|---|---|
| PL-300: Prepare data | Staged synthetic CSVs and documented transformations | Complete relevant Learn modules; record applied study evidence |
| PL-300: Model data | Semantic model, relationships, measures and independent benchmark assertions | Complete relevant Learn modules; retain study notes |
| Build dashboard | [PBIP v0.2 and methodology](../04-bi/README.md), five pages | Owner confirmed opening, refresh, visual inspection and headline KPI check on 23 Dec; detailed DAX/slicer QA below |
| Document dashboard decisions | [Dashboard documentation](../04-bi/dashboard-documentation.md), [performance-management scorecard](../04-bi/performance-management.md) | Documentation developed |
| Ship BI checkpoint | PBIP source and methodology are in draft PR | Add five privacy-safe screen captures; execute detailed DAX and Market/Channel slicer UAT |
| PL-300: Visualize/analyze + manage | Dashboard paging and visual design applied | Finish Learn domains and two recent practice assessments |
| Driver-based commercial forecast | [Workbook and methodology](../05-forecasting/README.md); three cases independently recalculated before/after export | Excel acceptance of case dropdown, chart, edits, forecast review |
| HP LIFE Basics of Finance + operating model | [Operating model, budget review and unit economics](../06-financial-model/README.md); scenario and sensitivity QA passed | HP LIFE completion evidence; manual Excel acceptance |
| Executive business case and scenario memo | [Business case](../06-financial-model/business-case.md), [executive analysis](../06-financial-model/executive-analysis.md) | Memo developed, assumptions explicitly hypothetical |
| PL-300 payment gate | Planned readiness criterion: two recent practice scores at least 80% | No evidence yet; defer payment/booking |
| Phase 2 release | Consolidated draft PR, README links and this checklist | Complete/record pending QA and learning; sponsor acceptance and main merge |

## Technical acceptance checklist (sponsor)

- [ ] Power BI Desktop: open the current PBIP v0.2, refresh, run the detailed DAX queries and compare to the expected results in [Desktop validation](../04-bi/desktop-validation.md). Test Market/Channel filter behavior including reset. Capture all five report pages at legible resolution using synthetic data only.
- [ ] Revenue forecast: open in Excel; on Summary C5 switch Base, Downside, Upside and compare FY revenue / December MRR to the [methodology](../05-forecasting/methodology.md). Check chart and edit a late-month visit input on a disposable copy; confirm Checks remain zero and missing selected input is flagged.
- [ ] Operating model: switch Summary C5 through all cases; compare cash and profitability to the [business case](../06-financial-model/business-case.md). On a copy, change contractor hours or opening cash and verify the corresponding cash and expense outputs. Restore inputs.
- [ ] Budget review: on a disposable copy enter a zero actual, over-budget cost, and partial operating components; verify coverage, unfavorable variance and matching-period aggregation. Clear actuals before public commit.
- [ ] Verify privacy-safe screenshots and documentation, complete remaining study evidence, and approve release. Record explicit deferrals rather than marking unfinished tasks complete.

## Phase 3 handoff

While owner-only QA and learning are pending, prepare the Week 5 GTM hypotheses and measurement plan without spending or executing a commercial launch. Phase 3 builds on the Phase 1 KPI definitions and Phase 2 scenario assumptions: validate target segments, positioning and channels, define launch gates and instrumentation, then design the B2C lifecycle/CRM operating model. Real user or billing data remains private.
