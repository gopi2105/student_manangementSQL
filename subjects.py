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
    def get_all(self):
        pass

    @abstractmethod
    def get_one(self, *args):
        pass

    @abstractmethod
    def get_by_subject(self, *args):
        pass


# subjects operations


class Subject(Database):
    def get_all(self):
        con = self._connect()
        cursor = con.cursor(dictionary=True)
        cursor.execute(
            """
            SELECT s.subject_id, s.subject_name, t.name 
            FROM subjects s
            JOIN teachers t ON s.teacher_id = t.teacher_id;
        """
        )
        subjects = cursor.fetchall()
        cursor.close()
        con.close()
        return subjects

    def get_one(self, subject_id):
        con = self._connect()
        cursor = con.cursor(dictionary=True)
        cursor.execute(
            """
            SELECT s.subject_id, s.subject_name, t.name 
            FROM subjects s
            JOIN teachers t ON s.teacher_id = t.teacher_id
            WHERE s.subject_id = %s;
        """,
            (subject_id,),
        )
        subject = cursor.fetchone()
        cursor.close()
        con.close()
        return subject

    def get_by_subject(self, subject_name):
        con = self._connect()
        cursor = con.cursor(dictionary=True)
        cursor.execute(
            """
            SELECT s.subject_id, s.subject_name, t.name 
            FROM subjects s
            JOIN teachers t ON s.teacher_id = t.teacher_id
            WHERE s.subject_name = %s;
        """,
            (subject_name,),
        )
        subject = cursor.fetchall()
        cursor.close()
        con.close()
        return subject


subject_api = Subject()


def register(app):
    @app.route("/subjects", methods=["GET"])
    def all_subjects():
        return jsonify(subject_api.get_all()), 200

    @app.route("/subjects/<int:id>", methods=["GET"])
    def get_subject(id):
        return jsonify(subject_api.get_one(id)), 200

    @app.route("/subjects/<string:subject_name>", methods=["GET"])
    def get_subject_by_name(subject_name):
        return jsonify(subject_api.get_by_subject(subject_name)), 200
