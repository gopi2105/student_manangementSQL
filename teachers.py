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
    def add(self, *args, **kwargs):
        pass

    @abstractmethod
    def update(self, *args, **kwargs):
        pass

    @abstractmethod
    def delete(self, *args):
        pass

# teacher CRUD operations

class Teacher(Database):
    def get_all(self):
        con = self._connect()
        cursor = con.cursor(dictionary=True)
        cursor.execute("SELECT * FROM teachers;")
        teachers = cursor.fetchall()
        cursor.close()
        con.close()
        return teachers

    def get_one(self, teacher_id):
        con = self._connect()
        cursor = con.cursor(dictionary=True)
        cursor.execute("SELECT * FROM teachers WHERE teacher_id=%s;", (teacher_id,))
        teacher = cursor.fetchone()
        cursor.close()
        con.close()
        return teacher

    def add(self, name, subject_specialization):
        con = self._connect()
        cursor = con.cursor(dictionary=True)
        cursor.execute(
            "INSERT INTO teachers (name, subject_specialization) VALUES (%s,%s)",
            (name, subject_specialization),
        )
        con.commit()
        cursor.close()
        con.close()
        return {"message": "Teacher created"}

    def update(self, teacher_id, name, subject_specialization):
        con = self._connect()
        cursor = con.cursor(dictionary=True)
        cursor.execute(
            "UPDATE teachers SET name=%s, subject_specialization=%s WHERE teacher_id=%s",
            (name, subject_specialization, teacher_id),
        )
        con.commit()
        cursor.close()
        con.close()
        return {"message": "Teacher updated"}

    def delete(self, teacher_id):
        con = self._connect()
        cursor = con.cursor(dictionary=True)
        cursor.execute("DELETE FROM teachers WHERE teacher_id=%s", (teacher_id,))
        con.commit()
        cursor.close()
        con.close()
        return {"message": "Teacher deleted"}


teacher_api = Teacher()


def register(app):
    @app.route("/teachers", methods=["GET"])
    def all_teachers():
        return jsonify(teacher_api.get_all()), 200

    @app.route("/teachers/<int:id>", methods=["GET"])
    def get_teacher(id):
        return jsonify(teacher_api.get_one(id)), 200

    @app.route("/teachers", methods=["POST"])
    @validate_teacher_data
    def add_teacher():
        data = request.get_json()
        return (
            jsonify(
                teacher_api.add(data.get("name"), data.get("subject_specialization"))
            ),
            200,
        )

    @app.route("/teachers/<int:id>", methods=["PUT"])
    @validate_teacher_data
    def update_teacher(id):
        data = request.get_json()
        return (
            jsonify(
                teacher_api.update(
                    id, data.get("name"), data.get("subject_specialization")
                )
            ),
            200,
        )

    @app.route("/teachers/<int:id>", methods=["DELETE"])
    def delete_teacher(id):
        return jsonify(teacher_api.delete(id)), 200


def validate_teacher_data(func):
    @wraps(func)
    def validate_function(*args, **kwargs):
        data = request.get_json()

        if not data:
            return jsonify({"error": "data missing"}), 400

        required = ["name", "subject_specialization"]
        missing = []
        for field in required:
            if field not in data:
                missing.append(field)

        if missing:
            return jsonify({"error": f"Missing fields: {', '.join(missing)}"}), 400

        return func(*args, **kwargs)

    return validate_function