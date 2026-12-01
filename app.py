import os
from flask import Flask, render_template, request, jsonify
from flask_cors import CORS
from dotenv import load_dotenv
from google import genai

load_dotenv()

app = Flask(__name__)
CORS(app)

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def chat():
    data = request.get_json()
    message = data.get("message", "").strip()
    if not message:
        return jsonify({"reply": "Please type a message."})
    try:
        response = client.models.generate_content(
model="gemini-3.5-flash",
            contents=message,
        )
        return jsonify({"reply": response.text})
    except Exception as e:
        print("Gemini error:", e)
        return jsonify({"reply": "Sorry, something went wrong. Please try again."})

if __name__ == "__main__":
    app.run(debug=True)