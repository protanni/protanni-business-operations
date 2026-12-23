# Phase 2 — BI & Modeling | Week 3 checkpoint

**Deliverable:** PROTANNI Business Operations BI v0.2  
**Status:** Power BI Desktop smoke test and initial headline KPI check passed (owner confirmation, 23 Dec 2026); portfolio screenshot capture and comprehensive UAT pending. Power BI Service deployment deferred by owner decision.

## Why this exists

Translate the Phase 1 KPI framework and validated SQL analysis into a repeatable, decision-oriented performance management report. PROTANNI is pre-launch; this exercise uses only the frozen, fully synthetic January–June 2026 fixture. None of the observed values, pricing inputs, benchmark targets or proposed decisions are claims about real business performance.

## Open the report

1. Clone or download the repository, keeping the complete `04-bi/PROTANNI_BI/` folder together.
2. Open [PROTANNI.pbip](PROTANNI_BI/PROTANNI.pbip) in Power BI Desktop on Windows.
3. Refresh via Home → Refresh. All twelve staged sources are embedded, so no database, account, gateway or local source path is required.
4. Review the five report tabs and Market/Channel slicers. If Desktop offers conversion from TMSL to TMDL, retain TMSL to reproduce this checkpoint. The project is supplied as editable, version-control-friendly PBIP rather than a binary PBIX.
5. For repeatable KPI checks, run [validation.dax](validation.dax) in DAX Query View and compare to [expected results](PROTANNI_BI/QA_EXPECTED_RESULTS.json).

## Evidence

| Artifact | Purpose |
|---|---|
| [Dashboard documentation](dashboard-documentation.md) | Decision questions, page logic, metric definitions, interpretation and limitations |
| [Performance management](performance-management.md) | Illustrative scorecard, variance analysis, corrective actions, operating and review cadence |
| [Model and metrics](model-and-metrics.md) | Data preparation, fact/dimension grains, filter paths, semantic definitions |
| [Desktop validation](desktop-validation.md) | What has been tested and what remains open |
| [Screenshots](screenshots/README.md) | Portfolio-safe capture checklist (actual images pending) |

## Reproduce the analytical input and static QA

From the repository root, using Node.js and Python 3 with jsonschema installed:

```bash
node 04-bi/export_source_csv.mjs
python 04-bi/validate_project.py
```

The exporter regenerates all twelve CSVs (4,825 records) directly from the pinned Phase 1 SQL fixture, checking data fingerprints, keys and referential integrity; generated CSVs are excluded from Git. The validator checks selected official Microsoft metadata/page schemas, semantic references, report bindings, canvas bounds, source bytes and independently recomputes 16 SQL-benchmark assertions. It does not execute Power Query or DAX.

## Evidence still required

- Capture the five report pages without personal/account information, including a demonstrable filtered view.
- Complete slicer and full DAX-query UAT and record the actual results.
- Study the PL-300 Microsoft Learn modules and practice assessments separately; no certification or exam-readiness claim follows from the dashboard.
- Power BI Service deployment is deferred; it is not required for opening or reproducing this portfolio report locally.

## References

[Phase 1 KPI framework](../01-business-context/kpi-framework.md) · [SQL Business-Question Pack](../03-sql/README.md) · [Synthetic Dataset](../02-data/synthetic-dataset/README.md) · [Microsoft Power BI Projects](https://learn.microsoft.com/en-us/power-bi/developer/projects/projects-overview) · [Enhanced report format](https://learn.microsoft.com/en-us/power-bi/developer/projects/projects-report)

The standard Microsoft base-theme resource CY26SU02 is from the public [PBIR scaffold sample](https://github.com/solid-data-public/powerbi-poc/tree/main/templates/pbir-base-theme); the PROTANNI editorial theme and report are original to this case.
