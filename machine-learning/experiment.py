from pathlib import Path
import json, time
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import IsolationForest
from sklearn.neighbors import LocalOutlierFactor
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import precision_score, recall_score, f1_score, confusion_matrix
ROOT=Path(__file__).resolve().parents[1]
df=pd.read_csv(ROOT/'datasets/synthetic.csv')
X=df.drop(columns='label'); y=df.label
a,b,c,d=train_test_split(X,y,test_size=.3,random_state=42,stratify=y)
sc=StandardScaler().fit(a[c==0]); train=sc.transform(a[c==0]); test=sc.transform(b)
results={}
def record(name,p,elapsed):
    results[name]={'precision':precision_score(d,p,zero_division=0),'recall':recall_score(d,p,zero_division=0),'f1':f1_score(d,p,zero_division=0),'confusion_matrix':confusion_matrix(d,p,labels=[0,1]).tolist(),'prediction_ms':elapsed}
for name,model in [('Isolation Forest',IsolationForest(random_state=42,contamination=.05)),('LOF',LocalOutlierFactor(novelty=True,contamination=.05))]:
    model.fit(train); t=time.perf_counter(); p=(model.predict(test)==-1).astype(int); record(name,p,(time.perf_counter()-t)*1000)
t=time.perf_counter(); p=((b.ph<6.5)|(b.ph>8.5)|(b.ntu>5)).astype(int);record('Regras',p,(time.perf_counter()-t)*1000)
out={'dataset':'synthetic','train_normal':len(train),'test':len(test),'metrics':results}
(ROOT/'machine-learning/results.json').write_text(json.dumps(out,indent=2))
print(json.dumps(out,indent=2))
