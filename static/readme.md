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
```

## Getting Started

### Prerequisites
- Python 3.8 or higher
- A Google Gemini API key

### Installation

1. **Clone the repository:**
   ```bash
   git clone https://github.com/Abdullah1yaseen/chatBot.git
   cd chatBot
   ```

2. **Create and activate a virtual environment (recommended):**
   ```bash
   python -m venv venv
   ```
   - **On Linux/macOS:**
     ```bash
     source venv/bin/activate
     ```
   - **On Windows:**
     ```bash
     venv\Scripts\activate
     ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up environment variables:**
   Create a `.env` file in the root directory (or copy `.env.example`) and add your Gemini API key:
   ```env
   GEMINI_API_KEY=your_api_key_here
   ```

5. **Run the application:**
   ```bash
   python app.py
   ```
   Open your browser and navigate to `http://127.0.0.1:5000`.

## Usage
Type any question related to Embedded Systems, microcontrollers, electronics, or IoT protocols into the chat input and press **Enter** or click **Send**. For unrelated topics, the assistant will politely remind you of its specialization.

## Contributing
Contributions are welcome! Feel free to open an issue or submit a pull request if you have suggestions for improvements or new features.

## License
This project is licensed under the MIT License - see the [LICENSE](https://www.google.com/search?q=LICENSE) file for details.
