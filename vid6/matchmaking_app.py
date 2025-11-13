from flask import Flask, request, jsonify
from flask_cors import CORS
import time
import threading
import uuid
import random

app = Flask(__name__)
CORS(app)

# In-memory data stores
players = {}  # player_id -> player info
lobbies = {}  # lobby_id -> list of player_ids
lobby_size = 5  # number of players per lobby

lock = threading.Lock()
waiting_players = []

@app.route('/login', methods=['POST'])
def login():
    data = request.json
    player_name = data.get('player_name')
    if not player_name:
        return jsonify({"error": "Missing player_name"}), 400

    player_id = str(uuid.uuid4())
    players[player_id] = {"id": player_id, "name": player_name}

    # Simulate processing delay
    time.sleep(0.05)

    return jsonify({"success": True, "player_id": player_id, "player_name": player_name})

@app.route('/match/request', methods=['POST'])
def request_match():
    data = request.json
    player_id = data.get('player_id')
    if not player_id or player_id not in players:
        return jsonify({"error": "Invalid or missing player_id"}), 400

    with lock:
        if player_id in waiting_players:
            return jsonify({"message": "Already waiting for a match"}), 200

        waiting_players.append(player_id)

        # Try to form a lobby if enough players are waiting
        if len(waiting_players) >= lobby_size:
            lobby_id = str(uuid.uuid4())
            assigned_players = waiting_players[:lobby_size]
            waiting_players[:lobby_size] = []
            lobbies[lobby_id] = assigned_players
            # Return lobby info to all assigned players
            # For simplicity, just return lobby info to the requesting player
            if player_id in assigned_players:
                return jsonify({
                    "success": True,
                    "lobby_id": lobby_id,
                    "players": [players[p]["name"] for p in assigned_players],
                    "message": "Match found, lobby created"
                })

    # If not enough players yet, return waiting status
    return jsonify({"success": True, "message": "Waiting for more players to join"})

@app.route('/lobby/<lobby_id>', methods=['GET'])
def get_lobby(lobby_id):
    with lock:
        if lobby_id not in lobbies:
            return jsonify({"error": "Lobby not found"}), 404
        player_ids = lobbies[lobby_id]
        player_names = [players[p]["name"] for p in player_ids]
    return jsonify({"lobby_id": lobby_id, "players": player_names})

@app.route('/health', methods=['GET'])
def health_check():
    return jsonify({"status": "healthy"})

if __name__ == '__main__':
    app.run(debug=True, port=5005)
