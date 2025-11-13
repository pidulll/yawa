from flask import Flask, request, jsonify
import time
import random

app = Flask(__name__)

# In-memory list simulating database storage
tax_forms = []

@app.route("/submit_tax", methods=["POST"])
def submit_tax():
    data = request.get_json()

    # Simulate server processing delay
    time.sleep(random.uniform(0.05, 0.2))

    form_data = {
        "citizen_id": data.get("citizen_id"),
        "income": data.get("income"),
        "tax_year": data.get("tax_year"),
        "status": "RECEIVED"
    }

    tax_forms.append(form_data)

    return jsonify({"message": "Tax form submitted", "details": form_data}), 200


@app.route("/")
def home():
    return jsonify({"message": "Tax Filing API Running"})


if __name__ == "__main__":
    app.run(debug=True)
