from flask import Flask, request, jsonify
import mysql.connector
from abc import ABC, abstractmethod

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
    def get(self):
        pass

    @abstractmethod
    def get_by_id(self, *args):
        pass

    @abstractmethod
    def high(self):
        pass

    @abstractmethod
    def passed(self):
        pass

    @abstractmethod
    def failed(self):
        pass


# marks operations


class Marks(Database):
    def get(self):
        con = self._connect()
        cursor = con.cursor(dictionary=True)
        cursor.execute(
            """
            SELECT s.name, sub.subject_name, m.marks_obtained
            FROM marks m
            JOIN students s ON m.student_id = s.student_id
            JOIN subjects sub ON m.subject_id = sub.subject_id
        """
        )
        marks = cursor.fetchall()
        cursor.close()
        con.close()
        return marks

    def get_by_id(self, student_id):
        con = self._connect()
        cursor = con.cursor(dictionary=True)
        cursor.execute(
            """
            SELECT s.name, sub.subject_name, m.marks_obtained
            FROM marks m
            JOIN students s ON m.student_id = s.student_id
            JOIN subjects sub ON m.subject_id = sub.subject_id
            WHERE s.student_id = %s
            """,
            (student_id,),
        )
        marks = cursor.fetchall()
        cursor.close()
        con.close()
        return marks

    def high(self):
        con = self._connect()
        cursor = con.cursor(dictionary=True)
        cursor.execute(
            """
            SELECT s.name, sub.subject_name, MAX(m.marks_obtained) AS highest_mark
            FROM marks m
            JOIN students s ON m.student_id = s.student_id
            JOIN subjects sub ON m.subject_id = sub.subject_id;
        """
        )
        highest = cursor.fetchone()
        cursor.close()
        con.close()
        return highest

    def passed(self):
        con = self._connect()
        cursor = con.cursor(dictionary=True)
        cursor.execute(
            """
            SELECT s.name, sub.subject_name, m.marks_obtained AS passed_students
            FROM marks m
            JOIN students s ON m.student_id = s.student_id
            JOIN subjects sub ON m.subject_id = sub.subject_id
            WHERE m.marks_obtained >= 35;
        """
        )
        passed_students = cursor.fetchall()
        cursor.close()
        con.close()
        return passed_students

    def failed(self):
        con = self._connect()
        cursor = con.cursor(dictionary=True)
        cursor.execute(
            """
            SELECT s.name, sub.subject_name, m.marks_obtained AS passed_students
            FROM marks m
            JOIN students s ON m.student_id = s.student_id
            JOIN subjects sub ON m.subject_id = sub.subject_id
            WHERE m.marks_obtained < 35;
        """
        )
        failed_students = cursor.fetchall()
        cursor.close()
        con.close()
        return failed_students


mark_api = Marks()


def register(app):
    @app.route("/marks", methods=["GET"])
    def all_marks():
        return jsonify(mark_api.get()), 200

    @app.route("/marks/<int:student_id>", methods=["GET"])
    def marks_by_student(student_id):
        return jsonify(mark_api.get_by_id(student_id)), 200

    @app.route("/highest_mark", methods=["GET"])
    def highest_mark():
        return jsonify(mark_api.high()), 200

    @app.route("/passed_students", methods=["GET"])
    def passed_students():
        return jsonify(mark_api.passed()), 200

    @app.route("/failed_students", methods=["GET"])
    def failed_students():
        return jsonify(mark_api.failed()), 200
