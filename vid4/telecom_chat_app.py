from flask import Flask, request, jsonify
from flask_cors import CORS
import time
import threading

app = Flask(__name__)
CORS(app)

# In-memory storage for chat messages (in production, use a database or message queue)
# Structure: { chat_id: [ { "user": ..., "message": ..., "timestamp": ... }, ... ] }
chat_messages = {}
lock = threading.Lock()

@app.route('/chat/<chat_id>/messages', methods=['GET'])
def get_messages(chat_id):
    """
    Get all messages for a chat session.
    """
    with lock:
        messages = chat_messages.get(chat_id, [])
    # Simulate some processing delay
    time.sleep(0.05)
    return jsonify(messages)

@app.route('/chat/<chat_id>/messages', methods=['POST'])
def post_message(chat_id):
    """
    Post a new message to a chat session.
    JSON body: { "user": "username", "message": "text" }
    """
    data = request.json
    user = data.get('user')
    message = data.get('message')

    if not user or not message:
        return jsonify({"error": "Missing user or message"}), 400

    msg = {
        "user": user,
        "message": message,
        "timestamp": time.time()
    }

    with lock:
        if chat_id not in chat_messages:
            chat_messages[chat_id] = []
        chat_messages[chat_id].append(msg)

    # Simulate some processing delay
    time.sleep(0.05)
    return jsonify({"success": True, "message": msg}), 201

@app.route('/health', methods=['GET'])
def health_check():
    return jsonify({"status": "healthy", "timestamp": time.time()})

if __name__ == '__main__':
    app.run(debug=True, port=5003)
