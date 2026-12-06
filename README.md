# TruthLens – Fake News Detection System

Academic demonstration project using Python, Flask, TF-IDF and Logistic Regression.

## Files
- `app.py` – Flask web application
- `model.pkl` – trained Logistic Regression classifier
- `vectorizer.pkl` – fitted TF-IDF vectorizer
- `train.csv` – small demo training dataset
- `test.csv` – sample input dataset (unlabelled)
- `templates/` – HTML pages
- `static/` – CSS and JavaScript
- `requirements.txt` – Python dependencies

## Setup
1. Install Python 3.10 or later.
2. Open a terminal in this project folder.
3. Create and activate a virtual environment (recommended):
   - Windows: `python -m venv venv`
   - Windows PowerShell: `.\venv\Scripts\Activate.ps1`
4. Install dependencies:
   `pip install -r requirements.txt`
5. Start the website:
   `python app.py`
6. Open `http://127.0.0.1:5000` in your browser.

## Important limitation
The included model is trained on only 40 synthetic demonstration examples (20 labelled Fake and 20 labelled Real). Its predictions are not reliable fact-checking results and should not be used to make real-world decisions. Replace the sample dataset with a large, carefully verified, labelled news dataset and evaluate the model on a separate held-out test set before presenting accuracy claims or deploying it.
