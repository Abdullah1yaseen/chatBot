# Embedded Systems & IoT AI Chatbot

A specialized web-based AI assistant built with **Flask** and the **Google Gemini API**. It is designed to help engineers, students, and makers understand concepts and build real-world projects in **Embedded Systems** and **IoT**.

## Features
- **Specialized Knowledge:** Tailored system instructions focused on ESP32/ESP-IDF, Arduino, Raspberry Pi, FreeRTOS, Embedded C/C++, Sensors, Electronics, MQTT, and Robotics.
- **Step-by-Step Explanations:** Provides practical, accurate technical answers and breaks down programming concepts clearly.
- **Clean Dark UI:** Responsive chat interface built with HTML, CSS, and vanilla JavaScript.
- **Powered by Gemini:** Uses the `google-genai` SDK with the `gemini-3.5-flash-lite` model.

## Tech Stack
- **Backend:** Python, Flask
- **AI Model:** Google Gemini API (`google-genai`)
- **Frontend:** HTML5, CSS3, JavaScript (Vanilla)
- **Environment Management:** `python-dotenv`

## Project Structure
```text
chatBot/
├── static/
│   ├── chat.js         # Frontend logic & API communication
│   └── style.css       # Styling & responsive dark theme
├── templates/
│   └── index.html      # Main chat interface
├── .env.example        # Environment variables template
├── .gitignore          # Ignored files (e.g., .env, venv)
├── ai.py               # Gemini API integration & system prompt
├── app.py              # Flask backend & routes
├── LICENSE             # MIT License
├── README.md           # Project documentation
└── requirements.txt    # Python dependencies
