from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)

def get_db_connection():
    conn = sqlite3.connect("student_records.db")
    conn.row_factory = sqlite3.Row
    return conn

@app.route("/")
def index():
    conn = get_db_connection()
    students = conn.execute("SELECT * FROM students").fetchall()
    conn.close()
    return render_template("index.html", students=students)

@app.route("/add", methods=["GET", "POST"])
def add_student():
    if request.method == "POST":
        roll_no = request.form["roll_no"]
        name = request.form["name"]
        course = request.form["course"]
        semester = request.form["semester"]
        marks = request.form["marks"]

        conn = get_db_connection()
        conn.execute(
            "INSERT INTO students (roll_no, name, course, semester, marks) VALUES (?, ?, ?, ?, ?)",
            (roll_no, name, course, semester, marks)
        )
        conn.commit()
        conn.close()
        return redirect("/")

    return render_template("add.html")

@app.route("/update/<int:roll_no>", methods=["GET", "POST"])
def update_student(roll_no):
    conn = get_db_connection()
    student = conn.execute("SELECT * FROM students WHERE roll_no = ?", (roll_no,)).fetchone()

    if request.method == "POST":
        name = request.form["name"]
        course = request.form["course"]
        semester = request.form["semester"]
        marks = request.form["marks"]

        conn.execute(
            "UPDATE students SET name=?, course=?, semester=?, marks=? WHERE roll_no=?",
            (name, course, semester, marks, roll_no)
        )
        conn.commit()
        conn.close()
        return redirect("/")

    conn.close()
    return render_template("update.html", student=student)

@app.route("/delete/<int:roll_no>")
def delete_student(roll_no):
    conn = get_db_connection()
    conn.execute("DELETE FROM students WHERE roll_no = ?", (roll_no,))
    conn.commit()
    conn.close()
    return redirect("/")

if __name__ == "__main__":
    app.run(debug=True)