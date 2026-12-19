# ChatGPT (OpenAI), 19 Dec 2026: verify model examples and test counts.
import joblib, json, pandas as pd, numpy as np
from model import features
model,threshold=joblib.load('forest.joblib')
for name,(values,label,expected) in json.load(open('examples.json')).items():
    score=model.predict_proba(features(*values))[0,1]
    assert np.isclose(score,expected)
    print(name, f'{score:.2%}', 'alert' if score>=threshold else 'pass', 'actual fraud:', bool(label))
for row in pd.read_csv('results.csv').itertuples():
    assert row.TP+row.FN==1642 and row.TN+row.FP==552440
    assert np.isclose(row.Recall,row.TP/1642)
    if row.TP+row.FP:
        assert np.isclose(row.Precision,row.TP/(row.TP+row.FP))
print('All checks passed.')
