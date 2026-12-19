# ChatGPT (OpenAI), 19 Dec 2026: generated training, evaluation and example selection.
import pandas as pd, numpy as np, sys, joblib, json
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import confusion_matrix,precision_recall_curve
from model import features,names
parts=[]
for x in pd.read_csv(sys.argv[1],chunksize=200000,usecols=['type','amount','oldbalanceOrg','newbalanceOrig','oldbalanceDest','newbalanceDest','isFraud']):
    x=x[x.type.isin(['TRANSFER','CASH_OUT'])].dropna()
    parts.append(np.column_stack([x.type=='CASH_OUT',x.iloc[:,1:]]))
raw=np.concatenate(parts)
del parts
X=features(*raw[:,:6].T)
y=raw[:,6].astype(int)
tr,hold=train_test_split(np.arange(len(y)),test_size=.4,stratify=y,random_state=42)
va,te=train_test_split(hold,test_size=.5,stratify=y[hold],random_state=42)
print([(len(i),sum(y[i])) for i in (tr,va,te)],flush=True)
def evaluate(label,pred):
    tn,fp,fn,tp=map(int,confusion_matrix(y[te],pred).ravel())
    print(label,tn,fp,fn,tp,flush=True)
    rows.append([label,tp,fp,fn,tn,tp/(tp+fp) if tp+fp else None,tp/(tp+fn),2*tp/(2*tp+fp+fn)])
rows=[]
evaluate('Never flag',np.zeros(len(te)))
lr=make_pipeline(StandardScaler(),LogisticRegression(max_iter=500))
lr.fit(X[tr],y[tr])
evaluate('Logistic',lr.predict(X[te]))
rf=RandomForestClassifier(n_estimators=40,max_depth=15,min_samples_leaf=2,n_jobs=3,random_state=42)
rf.fit(X[tr],y[tr])
p,r,t=precision_recall_curve(y[va],rf.predict_proba(X[va])[:,1])
k=np.flatnonzero(p[:-1]>=.90)[0]
cut=float(t[k])
print(cut,p[k],r[k],rf.feature_importances_)
scores=rf.predict_proba(X[te])[:,1]
evaluate('Forest default',scores>=.5)
evaluate('Forest tuned',scores>=cut)
pd.DataFrame(rows,columns=['Method','TP','FP','FN','TN','Precision','Recall','F1']).to_csv('results.csv',index=False)
joblib.dump((rf,cut),'forest.joblib',compress=3)
cases={}
for title,truth,flag in [('Routine transfer',0,0),('Flagged transaction',1,1),('Missed fraud',1,0),('False alarm',0,1)]:
    ids=np.flatnonzero((y[te]==truth)&((scores>=cut)==flag)&(raw[te,0]==0))
    if not len(ids): ids=np.flatnonzero((y[te]==truth)&((scores>=cut)==flag))
    if len(ids):
        i=ids[0]
        cases[title]=[raw[te[i],:6].tolist(),truth,float(scores[i])]
json.dump(cases,open('examples.json','w'))
