from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
from pathlib import Path
import joblib
import re
from nltk.corpus import stopwords

app = Flask(__name__)
CORS(app)

BASE_DIR = Path(__file__).resolve().parent

model = joblib.load(BASE_DIR / "model.pkl")
vectorizer = joblib.load(BASE_DIR / "vectorizer.pkl")

stop_words = set(stopwords.words("english"))

def clean_text(text):
    text = str(text).lower()
    text = re.sub(r'http\S+', '', text)
    text = re.sub(r'[^a-zA-Z\s]', '', text)
    words = text.split()
    words = [word for word in words if word not in stop_words]
    return " ".join(words)

@app.route("/")
def home():
    return send_from_directory(BASE_DIR, "finaldestination_ml.html")

@app.route("/predict", methods=["POST"])
def predict():
    data = request.get_json(silent=True) or {}
    news_text = data.get("text", "").strip()

    if not news_text:
        return jsonify({"error": "Please enter news content."}), 400

    cleaned = clean_text(news_text)
    features = vectorizer.transform([cleaned])

    prediction = int(model.predict(features)[0])
    probabilities = model.predict_proba(features)[0]

    label = "Real News" if prediction == 1 else "Fake News"

    return jsonify({
        "prediction": label,
        "class": prediction,
        "confidence": round(float(max(probabilities)) * 100, 2)
    })

if __name__ == "__main__":
    app.run(debug=True)
