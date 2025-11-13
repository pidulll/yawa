from flask import Flask, request, jsonify
import random

app = Flask(__name__)

@app.route('/api/search-flights', methods=['POST'])
def search_flights():
    data = request.json
    origin = data.get('origin')
    destination = data.get('destination')
    departure_date = data.get('departure_date')
    return_date = data.get('return_date')
    passengers = data.get('passengers', 1)

    # Generate dummy flights
    flights = []
    for i in range(10):
        flight = {
            "id": f"FL{1000 + i}",
            "origin": origin,
            "destination": destination,
            "departure_date": departure_date,
            "return_date": return_date,
            "price": round(random.uniform(100, 500), 2),
            "seats_available": 100,
            "airline": random.choice(["AirX", "FlyHigh", "SkyJet"]),
        }
        flights.append(flight)

    return jsonify({"flights": flights})

@app.route('/api/book-flight', methods=['POST'])
def book_flight():
    data = request.json
    flight_id = data.get('flight_id')
    passenger_info = data.get('passenger_info')
    payment_info = data.get('payment_info')

    # Simple validation
    if not flight_id or not passenger_info or not payment_info:
        return jsonify({"error": "Missing booking information"}), 400

    # Simulate booking confirmation
    confirmation_number = f"CN{random.randint(100000, 999999)}"

    return jsonify({
        "confirmation_number": confirmation_number,
        "flight_id": flight_id,
        "passenger": passenger_info,
        "status": "confirmed"
    })

@app.route('/health', methods=['GET'])
def health():
    return jsonify({"status": "healthy"})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
