import os

from dotenv import load_dotenv
from flask import Flask, jsonify, render_template, request
from google import genai
from google.genai import errors, types

load_dotenv()
client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])

app = Flask(__name__)


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/chat", methods=["POST"])
def chat():
    data = request.get_json()
    user_message = data.get("message", "")

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite", contents=user_message
    )

    reply = response.text
    return jsonify({"reply": reply})


if __name__ == "__main__":
    app.run(debug=True)
