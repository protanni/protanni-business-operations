# BI v0.2 — Validation and acceptance record

**Date:** 23 Dec 2026

This record distinguishes programmatic QA from Desktop results reported by the project owner. The assistant did not directly operate or render the Windows Power BI Desktop environment.

| Check | Result | Evidence |
|---|---|---|
| Source identity, embedded bytes, keys and row counts | Passed | 12 source tables, 4,825 rows; pinned SQL blob and SHA-256 manifest regenerated locally |
| Project/model/report static QA | Passed | 18 semantic tables, 26 relationships, 42 explicit DAX measures, 5 pages, 69 visual containers (includes headings and slicers), 10 selected schema checks |
| Independent synthetic SQL benchmark comparison | Passed | 16 assertions, based on the frozen fixture; not execution of M/DAX |
| v0.1 Desktop opening | Failed | Owner supplied an error identifying reserved table name `Measures` |
| v0.2 correction | Passed static QA | Renamed to `Business Metrics` in semantic table, partition/query-order metadata, and report visual bindings; data and formulas unchanged |
| v0.2 Desktop opening and graphs | Owner-confirmed pass | Owner reported the file opened well and charts looked good |
| Refresh and headline metrics | Owner-confirmed initial pass | Owner reported all good after being asked to refresh and compare signups 80, activation 63.75%, D30 55%, MRR $90, active paid 11, trial-to-paid 48% |
| Detailed DAX Query View execution | Pending | Run [validation.dax](validation.dax) and record actual output; no direct engine execution recorded |
| Market and Channel slicer UAT | Pending | Confirm filter behavior against denominator and segment checks, then clear filters |
| Actual report screenshots | Pending | Capture portfolio-safe pages according to [instructions](screenshots/README.md) |
| Microsoft Power BI Service publication | Deferred | Owner elected to continue the project offline after consumer-account sign-in was blocked. No Web publication or sharing claim. |

## Representative segment UAT (expected, not yet observed)

Use one filter at a time; before each test reset slicers. Compare exact counts as well as rounded rates.

| Page / test | Expected result |
|---|---|
| Acquisition, Channel = search | 50 qualified touches; 18 converted touches; 36% visitor conversion; 18 signup users; 11 activated (61.11%) |
| Acquisition, Channel = direct | 50 qualified touches; 13 converted/signup users; 10 activated (76.92%) |
| Engagement, Market = Brazil | 53 signups; 27 mature D30 retained (50.94%) |
| Engagement, Market = International | 27 signups; 17 mature D30 retained (62.96%) |
| Revenue, no filters | $90 June MRR; $8.18 ARPU; 11 active paid; $0 new MRR |
| Performance Review, clear all filters | Six illustrative benchmark comparison rows and direction-aware gap statuses |

Then verify page-local filter behavior, readable tooltip/axis labels, blank category treatment and formatting at the report's actual desktop size. Save without local cache/settings or external credentials in the public repository.

## Release boundary

This is an initial Desktop-confirmed technical checkpoint, not a fully signed-off production report. Completing screenshot capture and detailed UAT closes the Week 3 publication criterion. PL-300 training and certification are separate.
