from flask import Flask, jsonify, render_template, request

from ai import get_ai_response

app = Flask(__name__)


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/chat", methods=["POST"])
def chat():

    try:
        data = request.get_json()

        user_message = data.get("message", "").strip()

        if not user_message:
            return jsonify({"error": "Message cannot be empty"}), 400

        reply = get_ai_response(user_message)

        return jsonify({"reply": reply})

    except Exception as e:
        print("Error:", e)

        return jsonify({"error": "Something went wrong. Please try again."}), 500


if __name__ == "__main__":
    app.run(debug=False)
