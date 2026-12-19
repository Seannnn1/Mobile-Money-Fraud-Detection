# ChatGPT (OpenAI), 19 Dec 2026: portable decision tree export.
import joblib,json,pandas as pd
from model import names
rf,cut=joblib.load('forest.joblib')
def tree(t,i=0):
    if t.children_left[i]<0:return float(t.value[i,0,1])
    return [int(t.feature[i]),float(t.threshold[i]),tree(t,t.children_left[i]),tree(t,t.children_right[i])]
df=pd.read_csv('results.csv')
for k in ['Precision','Recall','F1']:df[k]=df[k].map(lambda x:'—' if pd.isna(x) else f'{x:.2%}')
html=open('layout.txt').read().replace('@TABLE',df.to_html(index=False,border=0)).replace('@DATA',json.dumps([json.load(open('examples.json')),cut,[tree(m.tree_) for m in rf.estimators_]]))
open('Demo.html','w',encoding='utf8').write(html)
