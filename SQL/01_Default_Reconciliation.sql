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
    Loans                  = COUNT(*),
    DisbursedEGP           = SUM(fl.LoanAmountEGP),
    ReportedDefaultLoans   = SUM(CASE WHEN dl.LoanStatusGroup IN ('Non-Performing', 'Written Off') THEN 1 ELSE 0 END),
    ReportedDefaultEGP     = SUM(CASE WHEN dl.LoanStatusGroup IN ('Non-Performing', 'Written Off') THEN fl.LoanAmountEGP ELSE 0 END),
    Dpd90Loans             = SUM(CASE WHEN ld.MaxDPD > 90 THEN 1 ELSE 0 END),
    Dpd90EGP               = SUM(CASE WHEN ld.MaxDPD > 90 THEN fl.LoanAmountEGP ELSE 0 END),
    StaleStatusLoans       = SUM(CASE WHEN ld.MaxDPD > 90 AND dl.LoanStatusGroup IN ('Active', 'Restructured') THEN 1 ELSE 0 END)
FROM dw.FactLoans AS fl
JOIN dw.DimLoan AS dl ON dl.LoanKey = fl.LoanKey
LEFT JOIN loan_dpd AS ld ON ld.LoanKey = fl.LoanKey;
