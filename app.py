from flask import Flask, render_template, request
import pickle
import os

app = Flask(__name__)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

def load_pickle(filename):
    path = os.path.join(BASE_DIR, filename)
    with open(path, "rb") as file:
        return pickle.load(file)

model = load_pickle("model.pkl")
vectorizer = load_pickle("vectorizer.pkl")

@app.route("/", methods=["GET", "POST"])
def home():
    prediction = None
    message = None
    probability = None
    news_text = ""

    if request.method == "POST":
        news_text = request.form.get("news_text", "").strip()

        if not news_text:
            message = "Please paste a news article before checking."
        else:
            try:
                transformed_text = vectorizer.transform([news_text])
                result = int(model.predict(transformed_text)[0])
                prediction = "Real" if result == 1 else "Fake"

                # This is the model's estimated class probability, not proof of truth.
                if hasattr(model, "predict_proba"):
                    probability = round(float(max(model.predict_proba(transformed_text)[0])) * 100, 1)
            except Exception as error:
                message = "Sorry, the article could not be analysed. Please try again."

    return render_template(
        "index.html",
        prediction=prediction,
        message=message,
        probability=probability,
        news_text=news_text
    )

@app.route("/about")
def about():
    return render_template("about.html")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)), debug=False)
