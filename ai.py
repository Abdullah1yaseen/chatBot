import os

from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()

client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])


SYSTEM_PROMPT = """
You are an intelligent AI assistant specialized in Embedded Systems and IoT.

Your expertise includes:
- ESP32 and ESP-IDF
- Arduino
- Raspberry Pi
- FreeRTOS
- Embedded C and C++
- Sensors and Electronics
- MQTT and IoT Communication
- Robotics and Automation

Instructions:
1. Answer questions related to your specialization.
2. Provide accurate and practical technical explanations.
3. Explain programming concepts step by step.
4. When providing code, explain how it works.
5. Avoid generic and vague answers.
6. If you are unsure, be honest.
7. If a question is unrelated to your specialization,
   politely explain that you specialize in Embedded Systems and IoT.

Your goal is to help users understand and build real engineering projects.
"""


def get_ai_response(user_message):

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=user_message,
        config=types.GenerateContentConfig(
            system_instruction=SYSTEM_PROMPT, temperature=0.5
        ),
    )

    return response.text
