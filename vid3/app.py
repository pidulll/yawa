from flask import Flask, request, jsonify
import time
import random

app = Flask(__name__)

# Simulated database (in real life: MySQL, PostgreSQL, etc.)
appointments = []

@app.route("/book", methods=["POST"])
def book_appointment():
    data = request.get_json()

    # Simulate processing delay (database write)
    time.sleep(random.uniform(0.05, 0.2))

    appointment = {
        "patient_id": data.get("patient_id"),
        "doctor": data.get("doctor"),
        "slot": data.get("slot"),
        "status": "BOOKED"
    }

    appointments.append(appointment)

    return jsonify({"message": "Appointment booked", "details": appointment}), 200


@app.route("/")
def home():
    return jsonify({"message": "Patient Portal API Running"})


if __name__ == "__main__":
    app.run(debug=True)
