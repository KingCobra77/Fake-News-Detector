from flask import Flask,render_template,request
import joblib
import re

MODEL = joblib.load("model/model.pkl")
VECTORIZER = joblib.load("model/vectorizer.pkl")

def clean_text(s):
    if s == None:
        return ""
    s = s.lower()

    s = re.sub(r"\W"," ",s)
    s = re.sub(r"\s+"," ",s)

    return s.strip()

app = Flask(__name__)

@app.route("/", methods=["GET"])
def running():
    return render_template("index.html")

@app.route("/predict", methods=["POST"])
def predict():
    text = request.form["text"]
    cleaned = clean_text(text)
    vector = VECTORIZER.transform([cleaned])
    pred = MODEL.predict(vector)

    if pred[0] == 1:
        result = "REAL"
    else:
        result = "FAKE"
    return render_template("index.html", result = result)

app.run(debug=True)