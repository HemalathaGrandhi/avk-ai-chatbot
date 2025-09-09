from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
import json
import os
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import linear_kernel
import numpy as np

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
FAQ_PATH = os.path.join(BASE_DIR, "faqs.json")

app = Flask(__name__, static_folder="static", static_url_path="/static")
CORS(app)

# Load FAQs
with open(FAQ_PATH, "r", encoding="utf-8") as f:
    faqs = json.load(f)

questions = [q["question"] for q in faqs]
answers = [q["answer"] for q in faqs]

# Create TF-IDF matrix
vectorizer = TfidfVectorizer(stop_words="english")
tfidf_matrix = vectorizer.fit_transform(questions)

SIMILARITY_THRESHOLD = 0.35

@app.route("/health", methods=["GET"])
def health():
    return jsonify({"status": "ok"})

@app.route("/chat", methods=["POST"])
def chat():
    data = request.json
    if not data or "message" not in data:
        return jsonify({"error": "Missing 'message' in request body"}), 400

    user_message = data["message"]
    user_vec = vectorizer.transform([user_message])
    cosine_similarities = linear_kernel(user_vec, tfidf_matrix).flatten()
    best_idx = np.argmax(cosine_similarities)
    best_score = float(cosine_similarities[best_idx])

    if best_score >= SIMILARITY_THRESHOLD:
        reply = answers[best_idx]
        source = "faq"
    else:
        reply = ("Sorry, I couldn't find a direct answer in the FAQ. "
                 "Please contact support at hr@avktechinc.com or ask another question.")
        source = "fallback"

    response = {
        "reply": reply,
        "score": best_score,
        "source": source
    }
    return jsonify(response)

@app.route("/")
def index():
    return send_from_directory(app.static_folder, "index.html")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)