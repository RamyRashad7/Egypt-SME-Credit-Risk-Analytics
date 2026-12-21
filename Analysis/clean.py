import pandas as pd, numpy as np, re
import os
U=os.environ.get('SME_DATA_DIR','../Data/Original/')
def pdate(s):
    s=s.astype(str).str.strip()
    out=pd.to_datetime(s,format='%Y-%m-%d',errors='coerce')
    m=out.isna()
    out[m]=pd.to_datetime(s[m],format='%d/%m/%Y',errors='coerce')
    m=out.isna()
    out[m]=pd.to_datetime(s[m],format='%d-%b-%y',errors='coerce')
    return out
def pamt(s):
    s=s.astype(str).str.upper().str.replace(r'[^0-9.\-]','',regex=True)
    return pd.to_numeric(s.replace('',np.nan),errors='coerce')
