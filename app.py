from flask import Flask
import students
import teachers
import subjects
import marks

app = Flask(__name__)

students.register(app)
teachers.register(app)
subjects.register(app)
marks.register(app)

if __name__ == "__main__":
    print("Connecting to DB > > > ")
    app.run(debug=True, port=2004)
