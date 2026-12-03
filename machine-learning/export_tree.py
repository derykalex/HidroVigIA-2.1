from pathlib import Path
import pandas as pd, json
from sklearn.tree import DecisionTreeClassifier
from sklearn.model_selection import train_test_split
r=Path(__file__).resolve().parents[1]
d=pd.read_csv(r/'datasets/synthetic.csv')
a,b,c,e=train_test_split(d.drop(columns='label'),d.label,test_size=.3,random_state=42,stratify=d.label)
t=DecisionTreeClassifier(max_depth=4,random_state=42).fit(a,c).tree_
model={'feature':t.feature.tolist(),'threshold':t.threshold.tolist(),'left':t.children_left.tolist(),'right':t.children_right.tolist(),'label':t.value.argmax(axis=2).flatten().tolist()}
(r/'machine-learning/model.js').write_text('const model='+json.dumps(model)+';')
