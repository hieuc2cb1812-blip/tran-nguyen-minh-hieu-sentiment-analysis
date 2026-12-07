import os
import re
import joblib
from flask import Flask, render_template, request

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MODEL_PATH = os.path.join(BASE_DIR, "best_sentiment_model.pkl")
VECTORIZER_PATH = os.path.join(BASE_DIR, "tfidf_vectorizer.pkl")

app = Flask(__name__)

model = None
vectorizer = None
load_error = None

try:
    if not os.path.exists(MODEL_PATH) or not os.path.exists(VECTORIZER_PATH):
        raise FileNotFoundError(
            "Chưa tìm thấy best_sentiment_model.pkl hoặc tfidf_vectorizer.pkl. "
            "Hãy đặt cả hai file cùng thư mục với app.py."
        )
    model = joblib.load(MODEL_PATH)
    vectorizer = joblib.load(VECTORIZER_PATH)
except Exception as exc:
    load_error = str(exc)

def clean_text(text):
    text = str(text).lower()
    text = re.sub(r"http\\S+|www\\S+", "", text)
    text = re.sub(r"@\\w+", "", text)
    text = re.sub(r"<.*?>", "", text)
    text = re.sub(r"[^a-z\\s]", " ", text)
    text = re.sub(r"\\s+", " ", text).strip()
    return text

@app.route("/", methods=["GET", "POST"])
def index():
    result = None
    original_text = ""
    error = load_error

    if request.method == "POST":
        original_text = request.form.get("review", "").strip()
        if not original_text:
            error = "Bạn hãy nhập nội dung cần phân tích."
        elif load_error:
            error = load_error
        else:
            cleaned = clean_text(original_text)
            if not cleaned:
                error = "Văn bản không có nội dung phù hợp để phân tích."
            else:
                features = vectorizer.transform([cleaned])
                prediction = int(model.predict(features)[0])
                if prediction == 1:
                    result = {"label": "Tích cực", "class": "positive",
                              "description": "Văn bản thể hiện cảm xúc tích cực."}
                else:
                    result = {"label": "Tiêu cực", "class": "negative",
                              "description": "Văn bản thể hiện cảm xúc tiêu cực."}

    return render_template("index.html", result=result,
                           original_text=original_text, error=error)

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)
