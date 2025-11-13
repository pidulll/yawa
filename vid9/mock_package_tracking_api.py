from flask import Flask, request, jsonify
import random
import time

app = Flask(__name__)

@app.route('/api/v1/track', methods=['GET'])
def track_package():
    tracking_id = request.args.get('tracking_id')
    if not tracking_id:
        return jsonify({"error": "Missing tracking_id"}), 400

    # Simulate some processing delay (e.g., 50-150 ms)
    time.sleep(random.uniform(0.05, 0.15))

    # Dummy tracking info
    status_options = ["In Transit", "Delivered", "Out for Delivery", "Exception", "Info Received"]
    response = {
        "tracking_id": tracking_id,
        "status": random.choice(status_options),
        "location": "Distribution Center",
        "estimated_delivery": "2025-09-15",
        "last_update": "2025-09-10T12:34:56Z"
    }
    return jsonify(response)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
