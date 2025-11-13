from flask import Flask, jsonify, request, session
from flask_cors import CORS
import time
import random

app = Flask(__name__)
CORS(app)
app.secret_key = 'banking-secret-key-123'

# Mock user database (in real app, use proper hashing and database)
USERS = {
    'user1': {'password': 'pass123', 'name': 'John Doe', 'balance': 5000.00},
    'user2': {'password': 'pass456', 'name': 'Jane Smith', 'balance': 12500.00},
    'user3': {'password': 'pass789', 'name': 'Bob Wilson', 'balance': 7500.00},
    'admin': {'password': 'admin123', 'name': 'Admin User', 'balance': 100000.00}
}

@app.route('/health', methods=['GET'])
def health_check():
    return jsonify({'status': 'healthy', 'timestamp': time.time()})

@app.route('/login', methods=['POST'])
def login():
    data = request.json
    username = data.get('username')
    password = data.get('password')
    
    # Simulate some processing time
    time.sleep(0.1 + random.uniform(0, 0.2))
    
    if not username or not password:
        return jsonify({'success': False, 'error': 'Username and password required'}), 400
    
    user = USERS.get(username)
    if user and user['password'] == password:
        session['user'] = username
        return jsonify({
            'success': True,
            'message': 'Login successful',
            'user': {
                'username': username,
                'name': user['name'],
                'balance': user['balance']
            }
        })
    else:
        return jsonify({'success': False, 'error': 'Invalid credentials'}), 401

@app.route('/logout', methods=['POST'])
def logout():
    session.pop('user', None)
    return jsonify({'success': True, 'message': 'Logged out'})

@app.route('/account/balance', methods=['GET'])
def get_balance():
    if 'user' not in session:
        return jsonify({'error': 'Not authenticated'}), 401
    
    user = USERS.get(session['user'])
    return jsonify({
        'balance': user['balance'],
        'currency': 'USD'
    })

if __name__ == '__main__':
    app.run(debug=True, port=5001)