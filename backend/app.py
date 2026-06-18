from flask import Flask, jsonify, request
from flask_cors import CORS

import db

app = Flask(__name__)
CORS(app)

# Instructions:
# - Use the functions in backend/db.py in your implementation.
# - You are free to use additional data structures in your solution
# - You must define and tell your tutor one edge case you have devised and how you have addressed this

@app.route("/students")
def get_students():
    """
    Route to fetch all students from the database
    return: Array of student objects
    """
    # TODO: replace with your implementation. This is a mock response
    return jsonify(db.get_all_students()), 200
    # return jsonify([
    #     {'course': 'COMP1531', 'id': 1, 'mark': 85, 'name': 'Alice Zhang'},
    #     {'course': 'COMP1531', 'id': 2, 'mark': 72, 'name': 'Bob Smith'}
    # ]), 200


@app.route("/students", methods=["POST"])
def create_student():
    """
    Route to create a new student
    param name: The name of the student (from request body)
    param course: The course the student is enrolled in (from request body)
    param mark: The mark the student received (from request body)
    return: The created student if successful
    """

    # Getting the request body - replace with your implementation
    student_data = request.json
    if not student_data:
        return jsonify({"error": "Request body is required"}), 404

    name = student_data.get("name")
    course = student_data.get("course")
    mark = student_data.get("mark")

    if not name or not course:
        return jsonify({"error": "name and course are required"}), 404


    if mark is None:
        student = db.insert_student(name, course, 0)
    else:
        if mark < 0 or mark > 100:
            return jsonify({"error": "mark should be between 0 and 100"}), 404
        student = db.insert_student(name, course, mark)
    return jsonify(student), 201


@app.route("/students/<int:student_id>", methods=["PUT"])
def update_student(student_id):
    """
    Route to update student details by id
    param name: The name of the student (from request body)
    param course: The course the student is enrolled in (from request body)
    param mark: The mark the student received (from request body)
    return: The updated student if successful
    """
    student_data = request.json
    if not student_data:
        return jsonify({"error": "Request body is required"}), 404

    name = student_data.get("name")
    course = student_data.get("course")
    mark = student_data.get("mark")

    if not name or not course:
        return jsonify({"error": "name and course are required"}), 404

    if mark is None:
        student = db.update_student(student_id, name=name, course=course, mark=0)
    else:
        if mark < 0 or mark > 100:
            return jsonify({"error": "mark should be between 0 and 100"}), 404
        student = db.update_student(student_id, name=name, course=course, mark=mark)

    if not student:
        return jsonify({"error": "Student not found in DB"}), 404

    return jsonify(student), 200


@app.route("/students/<int:student_id>", methods=["DELETE"])
def delete_student(student_id):
    """
    Route to delete student by id
    return: The deleted student
    """
    student = db.get_student_by_id(student_id)
    if not student:
        return jsonify({"error": "Student not found"}), 404

    db.delete_student(student_id)

    return jsonify(student), 200



@app.route("/stats")
def get_stats():
    """
    Route to show the stats of all student marks 
    return: An object with the stats (count, average, min, max)
    """

    students = db.get_all_students()
    if students:
        return jsonify({"count": 0, "average": 0, "min": 0, "max": 0}), 200

    count = 0
    average = 0
    mn = 1000000
    mx = 0
    for student in students:
        count += 1
        average += student.mark
        mn = min(mn, student.mark)
        mx = max(mx, student.mark)
    average = average / count

    if (count == 0):
        return jsonify({"count": 0, "average": 0, "min": 0, "max": 0}), 200
    else:
        return jsonify({"count": count "average": average, "min": mn, "max": mx}), 200


@app.route("/")
def health():
    """Health check."""
    return {"status": "ok"}


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
