# Tableau reconciliation (computed from `sme_geo.hyper`, 1,601 loan rows, joined to the validated 90+ DPD loan list)

| Definition | Loans | Disbursed value | % of value | Notes |
|---|---|---|---|---|
| Tableau `IsDefaultStrict` | 104 | EGP 34.24M | 3.72% | Identical to Power BI status-based default |
| Tableau `IsDefaultBroad` | 122 | EGP 43.66M | 4.75% | Strict + 18 Restructured/Rescheduled |
| 90+ DPD at 30 Jun 2026 (README) | 146 | EGP 56.86M | 6.18% | Primary definition |

- Every Broad default is also 90+ DPD (0 loans flagged by Tableau but not by DPD).
- 24 loans (all labelled Active) are 90+ DPD but flagged by neither Tableau definition.
- Even the Broad definition (4.75%) remains below the 5% NPL target, so the Tableau dashboards share the same blind spot as Power BI.
