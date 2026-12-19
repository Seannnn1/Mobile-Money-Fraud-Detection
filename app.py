# ChatGPT (OpenAI), 19 Dec 2026: generated Streamlit interface and scoring.
import json,joblib,streamlit as st,pandas as pd
from model import features,names
st.set_page_config(page_title='MoMo | Transaction review',layout='centered')
@st.cache_resource
def load():
    return joblib.load('forest.joblib')
rf,cut=load()
cases=json.load(open('examples.json'))
st.caption('PAYSIM    /    MOBILE MONEY    /    CS254')
st.title('Should we review this payment?')
check,results=st.tabs(['Check a transaction','Model results'])
with check:
    title=st.selectbox('Load a test case or edit any value',list(cases))
    v,truth,expected=cases[title]
    with st.form(title):
        cols=st.columns(2)
        c=cols[0].selectbox('Type',['Transfer','Cash out'],index=int(v[0]),key=title+'type')
        values=[int(c=='Cash out')]+[cols[i%2].number_input(names[i],min_value=0.,value=v[i],format='%.2f',key=title+str(i)) for i in range(1,6)]
        go=st.form_submit_button('Check transaction',type='primary')
    if go:
        s=rf.predict_proba(features(*values))[0,1]
        (st.warning if s>=cut else st.success)(f'{"Review needed" if s>=cut else "No alert"}  |  Score {s:.2%}  |  Threshold {cut:.2%}')
        if values==v: st.write('PaySim label: **'+('Fraud' if truth else 'Genuine')+'**')
    st.caption('Simulation only. A score is not proof of fraud. Use sample data only.')
with results:
    st.subheader('From transaction to alert')
    st.write('Balances and amount → Balance checks → 40 decision trees → Average score → Alert threshold')
    df=pd.read_csv('results.csv')
    for col in ["Precision","Recall"]: df[col]=df[col].map(lambda x: "—" if pd.isna(x) else f"{x:.2%}")
    st.table(df[['Method','TP','FP','FN','Precision','Recall']].round(4).fillna('—'))
    st.caption('TP = caught frauds · FP = false alarms · FN = missed frauds')
    st.bar_chart(pd.Series(rf.feature_importances_,index=names).sort_values(ascending=False).head(5),horizontal=True)
