# Mobile money fraud screening
Extract the entire ZIP. Double-click Demo.html to run locally, including offline. It contains the exported forest, not prerecorded answers. Choose an example and click Check transaction. Edit any amount to test new input. Only unchanged examples have known labels. Open How it works for the results.

## Streamlit and reproduction
From this directory with Python 3.12, run in a fresh virtual environment:
    python -m pip install -r requirements.txt
    python -m streamlit run app.py

Only load the trusted model delivered here. To reproduce from scratch, download the original single-CSV PaySim ZIP at https://www.kaggle.com/datasets/ealaxi/paysim1 and run:
    python train.py "path/to/paysim1.zip"
    python export.py

Restart Streamlit after retraining. Training needs several GB of memory. The dataset is not redistributed. Use the original PaySim column order. train.py reads 200,000 rows at a time, drops missing selected fields, filters TRANSFER and CASH_OUT, and splits by label (seed 42). Amounts are simulated units. Sender and recipient balances are observed before and after posting. The label is isFraud. Account IDs, time and the existing alert are excluded. model.py creates the nine features. results.csv holds test counts and metrics. Undefined precision is blank. examples.json holds input, label and score for each example. layout.txt and export.py produce the browser UI.
Run python verify.py to check example scores and metric arithmetic. Walkthrough.ipynb is an optional Jupyter notebook for reviewing the experiment.
