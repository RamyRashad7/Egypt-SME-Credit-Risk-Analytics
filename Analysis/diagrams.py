import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch,Rectangle
NAVY='#0B2545';TEAL='#1B998B';RED='#C8553D';AMB='#E9A23B';GREY='#8D99AE';LIGHT='#EEF1F6'
plt.rcParams['font.family']='DejaVu Sans'
def table(ax,x,y,name,cols,color,w=2.9,keys=()):
    lh=.27; h=lh*(len(cols)+1.3)
    ax.add_patch(Rectangle((x,y-h),w,h,fc='white',ec=color,lw=1.6,zorder=2))
    ax.add_patch(Rectangle((x,y-lh*1.3),w,lh*1.3,fc=color,ec=color,zorder=3))
    ax.text(x+.1,y-lh*.65,name,color='white',fontweight='bold',fontsize=9.5,va='center',zorder=4)
    for i,c in enumerate(cols):
        k=c in keys; ax.text(x+.12,y-lh*(1.3+i+.55),('PK  ' if c in keys and keys[0]==c else ('FK  ' if k else '     '))+c,fontsize=7.3,va='center',zorder=4,color=NAVY,fontweight='bold' if k else 'normal')
    return (x,y,w,h)
fig,ax=plt.subplots(figsize=(18,13)); ax.set_xlim(0,18); ax.set_ylim(0,13); ax.axis('off')
ax.text(.3,12.85,'Egypt SME Data Warehouse - Star Schema (dw schema)',fontsize=17,fontweight='bold',color=NAVY,va='top')
ax.text(.3,12.5,'Columns: SSMS diagram (DM.pdf). Relationships: read from the Power BI model. Solid = active, dashed = inactive. * = many side, 1 = one side.',fontsize=9.5,color=GREY,va='top')
T={}
D=['FullDate','Year','Quarter','Month','MonthName','YearMonth','MonthStartDate','Day','DayOfWeekNo','DayName','IsWeekend']
T['DimLoan']=table(ax,.6,12.0,'DimLoan',['LoanKey','LoanID','ProductType','Purpose / PurposeStd','CollateralType','LoanStatus','LoanStatusGroup','LoadedAt'],TEAL,3.4,('LoanKey',))
T['FactLoans']=table(ax,.6,8.9,'FactLoans (1,601 rows)',['LoanKey','CompanyKey','DisbursementDateKey','LoanAmountEGP','TermMonths','InterestRate','MonthlyInstallmentEGP'],NAVY,3.4,('LoanKey','CompanyKey','DisbursementDateKey'))
T['FactRepayments']=table(ax,.6,5.7,'FactRepayments (26,807 rows)',['RepaymentKey','InstallmentID','LoanKey','CompanyKey','InstallmentNo','DueDateKey','PaidDateKey','AmountDueEGP / _Est','AmountPaidEGP','AmountDueEstMethod'],NAVY,3.4,('RepaymentKey','LoanKey','CompanyKey','DueDateKey','PaidDateKey'))
T['DimDate']=table(ax,7.3,12.0,'DimDate',['DateKey']+D,TEAL,3.3,('DateKey',))
T['DimCompany']=table(ax,7.3,6.2,'DimCompany',['CompanyKey','CompanyID','CompanyName','Sector / SectorStd','Governorate / GovernorateStd','SizeCategory / SizeCategoryStd','Employees','RegistrationDate','TaxID','AccountOpenDate','LoadedAt'],TEAL,3.3,('CompanyKey',))
T['DimTransactionType']=table(ax,13.9,12.0,'DimTransactionType',['TransactionTypeKey','TxnType','Category','Channel'],TEAL,3.5,('TransactionTypeKey',))
T['FactTransactions']=table(ax,13.7,9.6,'FactTransactions (1,844,287 rows)',['TransactionKey','TxnID','DateKey','CompanyKey','TransactionTypeKey','AmountEGP','AmountEGP_Est','AmountEstMethod'],NAVY,3.9,('TransactionKey','DateKey','CompanyKey','TransactionTypeKey'))
T['FactMonthlyFinancials']=table(ax,13.7,5.9,'FactMonthlyFinancials (67,254 rows)',['MonthlyFinancialKey','CompanyKey','MonthDateKey','RevenueEGP / _Adj','ExpensesEGP / _Adj','ClosingBalanceEGP','TxnCount / _Adj','Pos/Transfer/CashSharePct','IsRevenueNegative','IsRevenueOutlier','IsClosingBalanceNegative','Revenue/Expenses/TxnCount FixMethod'],NAVY,3.9,('MonthlyFinancialKey','CompanyKey','MonthDateKey'))
def P(n,side,off=0):
    x,y,w,h=T[n]; return {'l':(x,y-h/2+off),'r':(x+w,y-h/2+off),'t':(x+w/2+off,y),'b':(x+w/2+off,y-h)}[side]
def link(pts,ls='-'):
    ax.plot([q[0] for q in pts],[q[1] for q in pts],color=NAVY,lw=1.4,ls=ls,zorder=1)
    ax.text(pts[0][0],pts[0][1],'*',color=RED,fontsize=14,ha='center',va='center',fontweight='bold',zorder=5); ax.text(pts[-1][0],pts[-1][1],'1',color=RED,fontsize=11,ha='center',va='center',fontweight='bold',zorder=5)
link([P('FactLoans','t'),P('DimLoan','b')])
link([P('FactRepayments','l',-.5),(0.25,P('FactRepayments','l',-.5)[1]),(0.25,11.2),(.6,11.2)],'--')
link([P('FactLoans','r'),P('DimCompany','l')]); link([P('FactRepayments','r'),P('DimCompany','l')])
link([P('FactTransactions','l'),P('DimCompany','r')]); link([P('FactMonthlyFinancials','l'),P('DimCompany','r')])
link([P('FactLoans','r',.5),P('DimDate','b',-.4)])
link([P('FactRepayments','r',1.1),P('DimDate','b',0)],'--')
link([P('FactTransactions','l',.9),P('DimDate','b',.4)],'--')
link([P('FactMonthlyFinancials','l',1.3),P('DimDate','b',.8)],'--')
link([P('FactTransactions','t'),P('DimTransactionType','b')])
ax.text(.3,1.4,'Notes: FactLoans -> DimCompany and FactLoans -> DimLoan are 1:1 with bi-directional filtering in the Power BI model. FactRepayments carries two date roles (DueDateKey, PaidDateKey); both are inactive\nrelationships to DimDate and are resolved in DAX (DueDate, PaidDate). Unpaid installments carry PaidDateKey = -1. Also in dw: bak_DimCompany_GovernorateStd (backup table, not part of the star).',fontsize=8.6,color=GREY,va='top')
plt.savefig('output/charts/star_schema.png',dpi=160,facecolor='white',bbox_inches='tight'); plt.close()
# architecture
fig,ax=plt.subplots(figsize=(17,7.4)); ax.set_xlim(0,17); ax.set_ylim(0,7.4); ax.axis('off')
ax.text(.3,7.0,'Solution Architecture — from raw CSV to credit-risk decisions',fontsize=17,fontweight='bold',color=NAVY)
def box(x,y,w,h,t,sub,col,tc='white'):
    ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle='round,pad=0.02,rounding_size=.12',fc=col,ec='none')); ax.text(x+w/2,y+h-.38,t,ha='center',color=tc,fontweight='bold',fontsize=11); ax.text(x+w/2,y+h/2-.25,sub,ha='center',va='center',color=tc,fontsize=8.6,linespacing=1.5)
def arr(x1,y1,x2,y2): ax.annotate('',(x2,y2),(x1,y1),arrowprops=dict(arrowstyle='-|>',color=NAVY,lw=1.8))
box(.3,3.3,2.7,2.4,'1  Sources','5 CSV files\n(synthetic, EGP)\nJul 2023 - Jun 2026\ncut-off 30 Jun 2026',GREY)
box(3.5,3.3,2.7,2.4,'2  Raw layer','companies_raw\nloans_raw\nrepayments_raw\nmonthly_financials_raw\ntransactions_raw',NAVY)
box(6.7,3.3,2.9,2.4,'3  Clean + model','Standardise dates, amounts,\nrates, categories; dedupe;\nflag + adjust outliers;\nbuild star schema (dw)',TEAL)
box(10.1,3.3,2.7,2.4,'4  Reporting layer','rpt views over dw\n(reported vs final\namounts, flags)',NAVY)
box(13.3,4.5,3.4,1.5,'5a  Power BI','6-page report, 27 measures,\nDirect model on dw tables',AMB,NAVY)
box(13.3,2.7,3.4,1.5,'5b  Tableau','4 dashboards, 14 worksheets,\nextracts from dw tables',AMB,NAVY)
for x in [3.0,6.2,9.6]: arr(x,4.5,x+.5,4.5)
arr(12.8,4.5,13.3,5.2); arr(12.8,4.2,13.3,3.5)
box(3.5,.5,9.3,1.8,'6  Decision layer: the credit-risk story','Default on 90+ DPD (as of 30 Jun 2026)  |  status-vs-DPD reconciliation  |  EAD = outstanding balance\nStage 3 loss  |  segment risk (size)  |  data-quality flags carried into every fact table',LIGHT,NAVY)
ax.text(.3,.35,'Note: layers 2-4 are evidenced by the table names in the Power BI model and DM.pdf (raw tables, dw, rpt). Staging/clean steps in SQL cannot be verified until the scripts are supplied.',fontsize=8.5,color=GREY)
plt.savefig('output/charts/architecture.png',dpi=170,facecolor='white',bbox_inches='tight'); plt.close()
