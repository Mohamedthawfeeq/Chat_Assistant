import os
from flask import Flask, request, jsonify, render_template, session
from flask_cors import CORS
from chatbot import CustomerSupportBot
from datetime import datetime
import uuid

app = Flask(__name__)
app.secret_key = "my-super-secret-flask-key-2024"
CORS(app)

bot = CustomerSupportBot()

@app.route("/")
def index():
    if "session_id" not in session:
        session["session_id"] = str(uuid.uuid4())
    return render_template("index.html")

@app.route("/api/chat", methods=["POST"])
def chat():
    data = request.get_json()
    user_message = data.get("message", "").strip()
    session_id = data.get("session_id", session.get("session_id", str(uuid.uuid4())))
    industry = data.get("industry", "general")

    if not user_message:
        return jsonify({"error": "Empty message"}), 400

    response = bot.get_response(user_message, session_id, industry)
    return jsonify({
        "response": response["message"],
        "type": response["type"],
        "timestamp": datetime.now().strftime("%I:%M %p"),
        "suggestions": response.get("suggestions", [])
    })

@app.route("/api/reset", methods=["POST"])
def reset():
    data = request.get_json()
    session_id = data.get("session_id", "")
    bot.reset_conversation(session_id)
    return jsonify({"status": "reset successful"})

@app.route("/api/industries", methods=["GET"])
def get_industries():
    return jsonify({
        "industries": [
            {"id": "ecommerce", "name": "E-Commerce", "icon": "🛒"},
            {"id": "banking", "name": "Banking", "icon": "🏦"},
            {"id": "healthcare", "name": "Healthcare", "icon": "🏥"},
            {"id": "general", "name": "General Support", "icon": "💬"}
        ]
    })

if __name__ == "__main__":
    print("🤖 AI Customer Support Chatbot is running!")
    print("📡 Visit: http://localhost:5000")
    app.run(debug=False, host="0.0.0.0", port=5000)
