WITH inst AS (
    SELECT
        fr.LoanKey,
        fr.InstallmentNo,
        n = COUNT(*) OVER (PARTITION BY fr.LoanKey),
        Paid = CASE
                 WHEN fr.PaidDateKey > 0
                     THEN COALESCE(fr.AmountPaidEGP, fr.AmountDueEGP, fr.AmountDueEGP_Est)
                 ELSE 0
               END
    FROM dw.FactRepayments AS fr
),
repaid AS (
    SELECT
        i.LoanKey,
        RepaidFutureValue = SUM(i.Paid * POWER(1 + fl.InterestRate / 12.0, i.n - i.InstallmentNo)),
        n = MAX(i.n)
    FROM inst AS i
    JOIN dw.FactLoans AS fl ON fl.LoanKey = i.LoanKey
    GROUP BY i.LoanKey
)
SELECT
    OutstandingEGP = SUM(
        CASE WHEN x.v < 0 THEN 0 ELSE x.v END
    )
FROM dw.FactLoans AS fl
LEFT JOIN repaid AS r ON r.LoanKey = fl.LoanKey
CROSS APPLY (
    SELECT v = fl.LoanAmountEGP * POWER(1 + fl.InterestRate / 12.0, COALESCE(r.n, 0)) - COALESCE(r.RepaidFutureValue, 0)
) AS x;
