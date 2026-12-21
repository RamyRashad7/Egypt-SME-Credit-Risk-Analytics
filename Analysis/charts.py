import json,pandas as pd,numpy as np,matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
S=json.load(open('output/results.json')); L=pd.read_csv('output/loans_scored.csv')
NAVY='#0B2545';TEAL='#1B998B';RED='#C8553D';AMB='#E9A23B';GREY='#8D99AE';LIGHT='#EEF1F6'
plt.rcParams.update({'font.family':'DejaVu Sans','axes.spines.top':False,'axes.spines.right':False,'axes.edgecolor':'#AAB','axes.titleweight':'bold','axes.titlesize':13,'font.size':11,'axes.titlecolor':NAVY})
def save(n): plt.tight_layout(); plt.savefig(f'output/charts/{n}.png',dpi=200,facecolor='white'); plt.close()
M=lambda v:v/1e6
# 1 reported vs dpd
fig,ax=plt.subplots(1,2,figsize=(11,4.6))
for a,(t,r,d,tgt) in zip(ax,[('By disbursed value',S['rep_rate_amt'],S['dpd_rate_amt'],0.05),('By number of loans',S['rep_rate_n'],S['dpd_rate_n'],None)]):
    b=a.bar(['Reported\n(status label)','90+ DPD\n(as of 30 Jun 2026)'],[r*100,d*100],color=[GREY,RED],width=.55)
    for x,v in zip(b,[r,d]): a.text(x.get_x()+x.get_width()/2,v*100+.2,f'{v*100:.2f}%',ha='center',fontweight='bold',color=NAVY)
    if tgt: a.axhline(5,color=NAVY,ls='--',lw=1.2); a.text(1.42,5.1,'NPL target 5%',ha='right',color=NAVY,fontsize=9)
    a.set_title(t); a.set_ylim(0,max(r,d)*100*1.25); a.set_ylabel('% of portfolio')
save('c1_reported_vs_dpd')
# 2 bridge (loans)
sg=S['stale_by_group']; vals=[S['rep_n'],sg['Active'],sg['Restructured']]; amt=[S['rep_amt'],S['stale_amt_by_group']['Active'],S['stale_amt_by_group']['Restructured']]
fig,a=plt.subplots(figsize=(11,4.8)); 
labs=['Reported\ndefaults','Labelled "Active"\nbut 90+ DPD','Labelled Restructured/\nRescheduled, 90+ DPD','90+ DPD\ndefaults']
bot=[0,vals[0],vals[0]+vals[1],0]; hts=[vals[0],vals[1],vals[2],S['dpd_n']]; cols=[GREY,RED,AMB,NAVY]
a.bar(labs,hts,bottom=bot,color=cols,width=.55)
tx=[f"{vals[0]} loans\nEGP {M(amt[0]):.1f}M",f"+{vals[1]} loans\nEGP {M(amt[1]):.1f}M",f"+{vals[2]} loans\nEGP {M(amt[2]):.1f}M",f"{S['dpd_n']} loans\nEGP {M(S['dpd_amt']):.1f}M"]
for i,(b,h,t) in enumerate(zip(bot,hts,tx)): a.text(i,b+h+3,t,ha='center',fontweight='bold',color=NAVY,fontsize=10)
a.set_ylim(0,185); a.set_ylabel('Loans'); a.set_title('42 loans past 90 days are not classified as defaulted in the status field'); save('c2_bridge')
# 3 as-of date
fig,ax=plt.subplots(1,2,figsize=(10,4.3))
for a,(t,k,f) in zip(ax,[('Loans with 90+ DPD',['pbi_asof_n','dpd_n'],'{:.0f}'),('% of disbursed value',['pbi_asof_rate_amt','dpd_rate_amt'],'{:.2f}%')]):
    v=[S[k[0]]*(100 if 'rate' in k[0] else 1),S[k[1]]*(100 if 'rate' in k[1] else 1)]; b=a.bar(['AsOfDate =\n1 Jun 2026\n(as built)','AsOfDate =\n30 Jun 2026\n(corrected)'],v,color=[GREY,TEAL],width=.5)
    for x,y in zip(b,v): a.text(x.get_x()+x.get_width()/2,y*1.02,f.format(y),ha='center',fontweight='bold',color=NAVY)
    a.set_title(t); a.set_ylim(0,max(v)*1.2)
save('c3_asof')
# 4 EAD
fig,ax=plt.subplots(1,2,figsize=(11,4.6))
b=ax[0].bar(['Total disbursed\n(principal)','Outstanding\nbalance (EAD)'],[M(S['total_disbursed']),M(S['ead_total'])],color=[GREY,NAVY],width=.5)
for x,v in zip(b,[M(S['total_disbursed']),M(S['ead_total'])]): ax[0].text(x.get_x()+x.get_width()/2,v+12,f'EGP {v:,.1f}M',ha='center',fontweight='bold',color=NAVY)
ax[0].set_title('Exposure base: disbursed vs outstanding'); ax[0].set_ylim(0,1050)
lab=['Reported\non disbursed','90+ DPD\non disbursed','Reported\non EAD','90+ DPD\non EAD']; v=[S['rep_rate_amt'],S['dpd_rate_amt'],S['ead_rate_rep'],S['ead_rate_dpd']]
b=ax[1].bar(lab,[x*100 for x in v],color=[GREY,RED,GREY,RED],width=.55)
for x,y in zip(b,v): ax[1].text(x.get_x()+x.get_width()/2,y*100+.3,f'{y*100:.1f}%',ha='center',fontweight='bold',color=NAVY)
ax[1].set_title('Default rate depends on the denominator'); ax[1].set_ylim(0,19); ax[1].set_ylabel('% of base')
save('c4_ead')
# 5 EL
LGD=.45; ead_open=L[L.group!='Closed'].ead.sum(); e3=S['ead_def90']; ep=ead_open-e3; pdp=S['dpd_rate_n']
el3=LGD*e3; elp=LGD*ep*pdp; S['EL_staged']=el3+elp; S['ead_perf']=ep; S['el3']=el3; S['elp']=elp; S['el3_status_only']=LGD*S['ead_rep']
json.dump(S,open('output/results.json','w'),indent=1,default=float)
fig,ax=plt.subplots(1,2,figsize=(11.5,4.8))
a=ax[0]; a.bar(['Status-only\nStage 3'],[M(S['el3_status_only'])],color=GREY,width=.45); a.bar(['Status-only\nStage 3'],[M(el3-S['el3_status_only'])],bottom=[M(S['el3_status_only'])],color=RED,width=.45)
a.bar(['90+ DPD\nStage 3'],[M(el3)],color=NAVY,width=.45)
a.text(0,M(el3)+.3,f"+EGP {M(el3-S['el3_status_only']):.1f}M\nunrecognised",ha='center',color=RED,fontweight='bold',fontsize=10); a.text(0,M(S['el3_status_only'])/2,f"{M(S['el3_status_only']):.1f}",ha='center',color='white',fontweight='bold')
a.text(1,M(el3)+.3,f'EGP {M(el3):.1f}M',ha='center',color=NAVY,fontweight='bold'); a.set_ylim(0,17); a.set_title('Loss on defaulted loans (LGD 45% x outstanding)'); a.set_ylabel('EGP millions')
a=ax[1]; names=['Dashboard\n(disbursed x\nstatus PD)','Corrected,\nStage 3\n(observed)','Corrected,\nperforming\n(PD proxy)','Corrected\ntotal']; 
v=[M(S['EL_original']),M(el3),M(elp),M(S['EL_staged'])]; b=a.bar(names,v,color=[GREY,NAVY,AMB,TEAL],width=.55)
for x,y in zip(b,v): a.text(x.get_x()+x.get_width()/2,y+.4,f'{y:.1f}',ha='center',fontweight='bold',color=NAVY)
a.set_ylim(0,32); a.set_title('Expected loss, EGP millions (illustrative)'); save('c5_el')
# 6 size vs sector CI
def wil(k,n,z=1.96):
    p=k/n; d=1+z*z/n; c=p+z*z/(2*n); h=z*np.sqrt(p*(1-p)/n+z*z/(4*n*n)); return p,(c-h)/d,(c+h)/d
fig,ax=plt.subplots(1,2,figsize=(12,4.8),gridspec_kw={'width_ratios':[1,1.5]})
for a,col,t,order in [(ax[0],'size','By company size (p = 0.001)',['Micro','Small','Medium']),(ax[1],'sector','By sector (p = 0.66, not significant)',None)]:
    g=L.groupby(col).def90.agg(['sum','count']); r=[(i,)+wil(x['sum'],x['count']) for i,x in g.iterrows()]
    r=sorted(r,key=lambda x:x[1],reverse=True) if order is None else [next(z for z in r if z[0]==o) for o in order]
    n=[z[0] for z in r]; p=np.array([z[1] for z in r])*100; lo=np.array([z[2] for z in r])*100; hi=np.array([z[3] for z in r])*100
    a.errorbar(range(len(n)),p,yerr=[p-lo,hi-p],fmt='o',color=NAVY if col=='size' else GREY,ecolor=RED if col=='size' else '#BBC',capsize=4,ms=7); 
    a.axhline(S['dpd_rate_n']*100,color=TEAL,ls='--',lw=1.2); a.set_xticks(range(len(n))); a.set_xticklabels(n,fontsize=9 if col=='sector' else 11,rotation=35 if col=='sector' else 0,ha='right' if col=='sector' else 'center'); a.set_title(t); a.set_ylim(0,21); a.set_ylabel('90+ DPD rate, % of loans (95% CI)')
ax[1].text(9.4,S['dpd_rate_n']*100+.5,'Portfolio 9.1%',color=TEAL,ha='right',fontsize=9); save('c6_heterogeneity')
# 7 vintage
v=L.groupby('vintage').apply(lambda d:pd.Series({'n':len(d),'rate':d.def90.mean()*100,'val':d[d.def90].P.sum()/d.P.sum()*100}),include_groups=False).sort_index()
fig,a=plt.subplots(figsize=(10.5,4.5)); b=a.bar(v.index,v.rate,color=[NAVY]*(len(v)-1)+[GREY],width=.6)
for x,(i,r) in zip(b,v.iterrows()): a.text(x.get_x()+x.get_width()/2,r.rate+.3,f'{r.rate:.1f}%',ha='center',fontweight='bold',color=NAVY,fontsize=9.5); a.text(x.get_x()+x.get_width()/2,.4,f'n={int(r.n)}',ha='center',color='white',fontsize=8.5)
a.set_ylabel('90+ DPD rate, % of loans'); a.set_title('Default rate by disbursement quarter (2025Q3 cohort is still immature)'); a.set_ylim(0,max(v.rate)*1.2); save('c7_vintage')
print(v.round(2).to_string()); print({k:round(S[k],1) for k in ['EL_original','EL_staged','el3','elp','el3_status_only','ead_perf']})
