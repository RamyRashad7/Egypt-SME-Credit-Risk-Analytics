WITH inst AS (
    SELECT
        fr.LoanKey,
        DPD = CASE
                WHEN fr.PaidDateKey IS NULL OR fr.PaidDateKey = -1
                    THEN DATEDIFF(DAY, d.FullDate, CAST('2026-06-30' AS date))
                ELSE DATEDIFF(DAY, d.FullDate, p.FullDate)
              END
    FROM dw.FactRepayments AS fr
    JOIN dw.DimDate AS d ON d.DateKey = fr.DueDateKey
    LEFT JOIN dw.DimDate AS p ON p.DateKey = fr.PaidDateKey
),
loan_dpd AS (
    SELECT LoanKey, MaxDPD = MAX(CASE WHEN DPD > 0 THEN DPD ELSE 0 END)
    FROM inst
    GROUP BY LoanKey
)
SELECT
    dl.LoanID,
    dl.LoanStatus,
    dl.LoanStatusGroup,
    dc.CompanyID,
    dc.SectorStd,
    dc.GovernorateStd,
    fl.LoanAmountEGP,
    ld.MaxDPD
FROM dw.FactLoans AS fl
JOIN dw.DimLoan AS dl ON dl.LoanKey = fl.LoanKey
JOIN dw.DimCompany AS dc ON dc.CompanyKey = fl.CompanyKey
JOIN loan_dpd AS ld ON ld.LoanKey = fl.LoanKey
WHERE ld.MaxDPD > 90
  AND dl.LoanStatusGroup IN ('Active', 'Restructured')
ORDER BY ld.MaxDPD DESC;
