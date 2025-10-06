from flask import request, jsonify
import mysql.connector
from abc import ABC, abstractmethod
from functools import wraps

# database connection


class Database(ABC):
    def __init__(
        self,
        host="localhost",
        user="dckap",
        password="Dckap2023Ubuntu",
        database="student_management",
    ):
        self.__db_connect = {
            "host": host,
            "user": user,
            "password": password,
            "database": database,
        }

    def _connect(self):
        return mysql.connector.connect(**self.__db_connect)

    @abstractmethod
    def get_all(self):
        pass

    @abstractmethod
    def get_one(self, *args):
        pass

    @abstractmethod
    def add(self, **kwargs):
        pass

    @abstractmethod
    def update(self, *args, **kwargs):
        pass

    @abstractmethod
    def delete(self, *args):
        pass


# student CRUD operations


class Student(Database):
    def get_all(self):
        con = self._connect()
        cursor = con.cursor(dictionary=True)
        cursor.execute("SELECT * FROM students;")
        students = cursor.fetchall()
        cursor.close()
        con.close()
        return students

    def get_one(self, student_id):
        con = self._connect()
        cursor = con.cursor(dictionary=True)
        cursor.execute("SELECT * FROM students WHERE student_id=%s;", (student_id,))
        student = cursor.fetchone()
        cursor.close()
        con.close()
        return student

    def add(self, name, age, email):
        con = self._connect()
        cursor = con.cursor(dictionary=True)
        cursor.execute(
            "INSERT INTO students (name, age, email) VALUES (%s, %s, %s)",
            (name, age, email),
        )
        con.commit()
        cursor.close()
        con.close()
        return {"message": "Student added"}

    def update(self, student_id, name, age, email):
        con = self._connect()
        cursor = con.cursor(dictionary=True)
        cursor.execute(
            "UPDATE students SET name=%s, age=%s, email=%s WHERE student_id=%s",
            (name, age, email, student_id),
        )
        con.commit()
        cursor.close()
        con.close()
        return {"message": "Student updated"}

    def delete(self, student_id):
        con = self._connect()
        cursor = con.cursor(dictionary=True)
        cursor.execute("DELETE FROM students WHERE student_id=%s", (student_id,))
        con.commit()
        cursor.close()
        con.close()
        return {"message": "Student deleted"}


student_api = Student()


def register(app):
    @app.route("/students", methods=["GET"])
    def all_students():
        return jsonify(student_api.get_all()), 200

    @app.route("/students/<int:id>", methods=["GET"])
    def get_student(id):
        return jsonify(student_api.get_one(id)), 200

    @app.route("/students/", methods=["POST"])
    @validate_student_data
    def add_student():
        data = request.get_json()
        return (
            jsonify(
                student_api.add(data.get("name"), data.get("age"), data.get("email"))
            ),
            200,
        )

    @app.route("/students/<int:id>", methods=["PUT"])
    @validate_student_data
    def update_student(id):
        data = request.get_json()
        return (
            jsonify(
                student_api.update(
                    id, data.get("name"), data.get("age"), data.get("email")
                )
            ),
            200,
        )

    @app.route("/students/<int:id>", methods=["DELETE"])
    def delete_student(id):
        return jsonify(student_api.delete(id)), 200


# decorator


def validate_student_data(func):
    @wraps(func)
    def validate_function(*args, **kwargs):
        data = request.get_json()

        if not data:
            return jsonify({"error": "data missing"}), 400

        required = ["name", "age", "email"]
        missing = []
        for field in required:
            if field not in data:
                missing.append(field)

        if missing:
            return jsonify({"error": f"Missing fields: {', '.join(missing)}"}), 400

        if not isinstance(data["age"], int) or data["age"] <= 0:
            return jsonify({"error": "Age must be a positive integer"}), 400

        if "@" not in data["email"]:
            return jsonify({"error": "Invalid email format"}), 400

        return func(*args, **kwargs)

    return validate_function
