# ChatGPT (OpenAI), 19 Dec 2026: test Streamlit examples.
from streamlit.testing.v1 import AppTest
import json
app=AppTest.from_file('app.py').run(timeout=30)
assert not app.exception,app.exception
for label,(_,truth,score) in json.load(open('examples.json')).items():
 app.selectbox[0].select(label).run()
 app.button[0].click().run()
 assert not app.exception,app.exception
 v=(list(app.warning)+list(app.success))[0].value
 print(v);assert f'{score:.2%}' in v
