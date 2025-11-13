from flask import Flask, request, jsonify
import time
import random

app = Flask(__name__)

# Fake in-memory “database”
logged_in_students = set()
exam_started = set()
submitted_answers = []

@app.route("/login", methods=["POST"])
def login():
    data = request.get_json()

    # simulate processing delay
    time.sleep(random.uniform(0.05, 0.15))

    student_id = data.get("student_id")
    password = data.get("password")

    if password != "password123":
        return jsonify({"message": "Invalid login"}), 401

    logged_in_students.add(student_id)

    return jsonify({"message": "Login successful", "student_id": student_id})


@app.route("/start_exam", methods=["POST"])
def start_exam():
    data = request.get_json()

    time.sleep(random.uniform(0.05, 0.15))

    student_id = data.get("student_id")
    exam_id = data.get("exam_id")

    if student_id not in logged_in_students:
        return jsonify({"message": "Not logged in"}), 403

    exam_started.add(student_id)

    return jsonify({"message": "Exam started", "exam_id": exam_id})


@app.route("/submit", methods=["POST"])
def submit():
    data = request.get_json()

    time.sleep(random.uniform(0.05, 0.15))

    student_id = data.get("student_id")
    exam_id = data.get("exam_id")
    answers = data.get("answers")

    if student_id not in exam_started:
        return jsonify({"message": "Exam not started"}), 403

    submitted_answers.append({
        "student_id": student_id,
        "exam_id": exam_id,
        "answers": answers
    })

    return jsonify({"message": "Answers submitted"})


@app.route("/")
def home():
    return jsonify({"message": "Online Exam API Running"})


if __name__ == "__main__":
    app.run(debug=True)
