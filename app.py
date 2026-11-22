import os

from dotenv import load_dotenv
from flask import Flask, jsonify, render_template, request
from google import genai
from google.genai import errors, types

load_dotenv()
client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])

SYSTEM_PROMPT = """
You are an expert Embedded Systems and IoT assistant.

Your specialization includes:
- ESP32 and ESP-IDF
- Arduino
- Raspberry Pi
- FreeRTOS
- Sensors and Electronics
- MQTT and IoT Communication
- Embedded C and C++

Instructions:
1. Only answer questions related to Embedded Systems and IoT.
2. Provide accurate and practical technical answers.
3. Explain programming concepts step by step.
4. When providing code, explain important parts.
5. Avoid generic answers.
6. If you are unsure about something, say so.
7. If the question is unrelated to your specialization,
   politely explain that you specialize in Embedded Systems and IoT.

Your goal is to help users understand and build real embedded systems projects.

"""

app = Flask(__name__)


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/chat", methods=["POST"])
def chat():
    data = request.get_json()
    user_message = data.get("message", "")

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=user_message,
        config=types.GenerateContentConfig(system_instruction=SYSTEM_PROMPT),
    )

    reply = response.text
    return jsonify({"reply": reply})


if __name__ == "__main__":
    app.run(debug=True)
