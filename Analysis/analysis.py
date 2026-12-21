import sys,json; sys.path.insert(0,'.')
from clean import *
CUT=pd.Timestamp('2026-06-30'); PBI_ASOF=pd.Timestamp('2026-06-01')
C=pd.read_csv(U+'companies.csv',encoding='utf-8-sig',dtype=str).drop_duplicates('company_id')
gm={'al qahira':'Cairo','alex':'Alexandria','assiut':'Assiut','asyut':'Assiut','bani suef':'Beni Suef','dakahleya':'Dakahlia','dumyat':'Damietta','el beheira':'Beheira','el fayoum':'Fayoum','el giza':'Giza','el minya':'Minya','el suez':'Suez','gharbeya':'Gharbia','ismailiya':'Ismailia','monufia':'Menoufia','portsaid':'Port Said','qalyubiya':'Qalyubia','sharkia':'Sharqia','suhag':'Sohag'}
g=C.governorate.str.strip().str.lower(); C['gov']=g.map(gm).fillna(g.str.title())
C['sector']=C.sector.str.strip().str.title().str.replace('It ','IT ').str.replace('&','&')
C['size']=C.size_category.str.strip().str.title()
L=pd.read_csv(U+'loans.csv',encoding='utf-8-sig',dtype=str).drop_duplicates('loan_id')
R=pd.read_csv(U+'repayments.csv',encoding='utf-8-sig',dtype=str).drop_duplicates('installment_id')
L['P']=pamt(L.loan_amount); L['disb']=pdate(L.disbursement_date); L['term']=L.term_months.astype(int)
ir=L.interest_rate.astype(str).str.replace('%','').astype(float); L['rate']=np.where(ir>1,ir/100,ir)
L['pmt']=pamt(L.monthly_installment); L['stat']=L.status.str.strip().str.lower()
L['product']=L.product_type.str.strip().str.title(); L['collateral']=L.collateral_type.str.strip().str.title(); L['purpose_s']=L.purpose.str.strip().str.title()
L=L.merge(C[['company_id','gov','sector','size']],on='company_id',how='left')
grp={'active':'Active','performing':'Active','regular':'Active','closed':'Closed','paid off':'Closed','settled':'Closed','default':'Non-Performing','defaulted':'Non-Performing','npl':'Non-Performing','non-performing':'Non-Performing','w/o':'Written Off','written off':'Written Off','charged off':'Written Off','rescheduled':'Restructured','restructured':'Restructured'}
L['group']=L.stat.map(grp)
R['due']=pdate(R.due_date); R['paid']=pdate(R.paid_date); R['ad']=pamt(R.amount_due); R['ap']=pamt(R.amount_paid)
R=R.merge(L[['loan_id','pmt']],on='loan_id')
R['ad_c']=R.ad.fillna(R.pmt)
R['ap_c']=np.where(R.paid.notna(),R.ap.fillna(R.ad_c),0.0)
R['ap_assumed']=(R.paid.notna()&R.ap.isna())
def dpd(asof): 
    d=np.where(R.paid.isna(),(asof-R.due).dt.days,(R.paid-R.due).dt.days); return np.clip(d,0,None)
R['dpd']=dpd(CUT); R['dpd_pbi']=dpd(PBI_ASOF)
mx=R.groupby('loan_id').dpd.max(); mxp=R.groupby('loan_id').dpd_pbi.max()
L['maxdpd']=L.loan_id.map(mx); L['maxdpd_pbi']=L.loan_id.map(mxp)
L['def90']=L.maxdpd>90; L['def90_pbi']=L.maxdpd_pbi>90
L['reported_def']=L.group.isin(['Non-Performing','Written Off'])
# outstanding balance
bal={}
resid_closed=[]
for lid,gdf in R.sort_values(['loan_id','installment_no'],key=lambda s:s.astype(int) if s.name=='installment_no' else s).groupby('loan_id'):
    r=L.loc[L.loan_id==lid].iloc[0]; b=r.P; i=r.rate/12
    for _,x in gdf.iterrows(): b=b*(1+i)-x.ap_c
    bal[lid]=b
L['ead_raw']=L.loan_id.map(bal)
# loans without installments yet (disbursed after last due) -> full principal
L['ead_raw']=L.ead_raw.fillna(L.P)
L['ead']=L.ead_raw.clip(lower=0)
closed=L.group=='Closed'
print('closed loans residual (model) mean abs % of P',round((L[closed].ead_raw.abs()/L[closed].P).mean()*100,2),'max EGP',round(L[closed].ead_raw.abs().max()))
print('no-installment loans',L.loan_id.map(R.groupby('loan_id').size()).isna().sum())
S={}
n=len(L); P=L.P.sum()
S['loans']=n; S['companies']=int(C.company_id.nunique()); S['installments']=len(R); S['total_disbursed']=P
S['rep_n']=int(L.reported_def.sum()); S['rep_amt']=L[L.reported_def].P.sum(); 
S['dpd_n']=int(L.def90.sum()); S['dpd_amt']=L[L.def90].P.sum()
S['pbi_asof_n']=int(L.def90_pbi.sum()); S['pbi_asof_amt']=L[L.def90_pbi].P.sum()
for k in ['rep','dpd','pbi_asof']: S[k+'_rate_n']=S[k+'_n']/n; S[k+'_rate_amt']=S[k+'_amt']/P
st=L[L.def90&~L.reported_def]
S['stale_n']=len(st); S['stale_amt']=st.P.sum(); S['stale_by_group']=st.group.value_counts().to_dict(); S['stale_amt_by_group']=st.groupby('group').P.sum().to_dict()
S['stale_by_label']=st.stat.value_counts().to_dict()
S['reported_not_dpd']=int((L.reported_def&~L.def90).sum())
S['crosstab']=pd.crosstab(L.group,L.def90).to_dict()
S['ead_total']=L.ead.sum(); S['ead_def90']=L[L.def90].ead.sum(); S['ead_rep']=L[L.reported_def].ead.sum()
S['ead_rate_dpd']=S['ead_def90']/S['ead_total']; S['ead_rate_rep']=S['ead_rep']/S['ead_total']
S['ead_stale']=st.ead.sum()
S['ead_by_group']=L.groupby('group').ead.sum().to_dict()
act=L[L.group.isin(['Active','Restructured','Non-Performing','Written Off'])]
S['ead_open_total']=act.ead.sum()
LGD=0.45
S['EL_original']=S['rep_rate_n']*LGD*P
S['EL_ead_portfolioPD']=S['dpd_rate_n']*LGD*S['ead_total']
S['stage3_LGDxEAD']=LGD*S['ead_def90']
S['stage3_LGDxEAD_stale']=LGD*S['ead_stale']
S['ap_assumed_n']=int(R.ap_assumed.sum()); S['ad_blank_n']=int(R.ad.isna().sum())
S['unpaid_inst']=int(R.paid.isna().sum()); S['unpaid_gt90']=int(((R.dpd>90)&R.paid.isna()).sum())
S['late_paid_gt90']=int(((R.dpd>90)&R.paid.notna()).sum())
# sensitivity: ap assumed = 0 
b2={}
for lid,gdf in R.assign(ap_alt=np.where(R.paid.notna(),R.ap.fillna(0),0)).sort_values(['loan_id']).groupby('loan_id'):
    pass
json.dump(S,open('output/results.json','w'),indent=1,default=float)
def seg(col):
    t=L.groupby(col).apply(lambda d:pd.Series({'loans':len(d),'disbursed':d.P.sum(),'rep_n':d.reported_def.sum(),'dpd_n':d.def90.sum(),'rep_amt':d[d.reported_def].P.sum(),'dpd_amt':d[d.def90].P.sum(),'ead':d.ead.sum(),'ead_def':d[d.def90].ead.sum()}),include_groups=False)
    t['rep_rate_amt']=t.rep_amt/t.disbursed; t['dpd_rate_amt']=t.dpd_amt/t.disbursed; t['dpd_rate_n']=t.dpd_n/t.loans; t['rep_rate_n']=t.rep_n/t.loans
    return t.sort_values('dpd_rate_amt',ascending=False)
L['vintage']=L.disb.dt.to_period('Q').astype(str)
L['amt_bucket']=pd.cut(L.P,[0,250000,500000,1000000,1e12],labels=['<250K','250-500K','500K-1M','1M+'],right=False)
L['term_s']=L.term.astype(str)+'m'
for c in ['sector','gov','size','product','collateral','purpose_s','term_s','amt_bucket','vintage']:
    seg(c).to_csv(f'output/seg_{c}.csv')
L.to_csv('output/loans_scored.csv',index=False)
st[['loan_id','company_id','stat','group','P','ead','maxdpd','sector','gov']].sort_values('maxdpd',ascending=False).to_csv('output/stale_status_loans.csv',index=False)
for k,v in S.items(): 
    if not isinstance(v,dict): print(k, round(v,4) if isinstance(v,float) else v)
    else: print(k,v)
for c in ['sector','collateral','size','product','term_s','vintage']:
    print('\n',c); print(seg(c)[['loans','dpd_n','dpd_rate_amt','rep_rate_amt']].round(4).to_string())
