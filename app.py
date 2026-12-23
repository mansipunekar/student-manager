import sqlite3
import os
from flask import Flask, render_template, request, redirect, url_for, abort

app = Flask(__name__)

DB = os.path.join(os.path.dirname(os.path.abspath(__file__)), "students.db")


@app.before_request
def check_password():
    password = os.environ.get("APP_PASSWORD")
    auth = request.authorization
    if password and (not auth or auth.password != password):
        return "Login required", 401, {"WWW-Authenticate": "Basic"}

def query(sql, values=()):
    """Run one SQL command and return any rows."""
    conn = sqlite3.connect("students.db")
    conn.row_factory = sqlite3.Row
    try:
        with conn:  # saves changes automatically
            return conn.execute(sql, values).fetchall()
    finally:
        conn.close()


@app.route("/")
def index():
    students = query("SELECT * FROM students ORDER BY id")
    return render_template("index.html", students=students)


@app.route("/add", methods=["GET", "POST"])
@app.route("/edit/<int:id>", methods=["GET", "POST"])
def save(id=None):
    student, error = None, None

    if id:
        rows = query("SELECT * FROM students WHERE id = ?", (id,))
        if not rows:
            abort(404)
        student = rows[0]

    if request.method == "POST":
        student = request.form
        values = [request.form[f].strip() for f in ("name", "roll_no", "course", "email")]
        try:
            if not all(values):
                error = "All fields are required."
            elif id:
                query("UPDATE students SET name=?, roll_no=?, course=?, email=? WHERE id=?",
                      values + [id])
                return redirect(url_for("index"))
            else:
                query("INSERT INTO students (name, roll_no, course, email) VALUES (?, ?, ?, ?)",
                      values)
                return redirect(url_for("index"))
        except sqlite3.IntegrityError:
            error = "That roll number or email already exists."

    return render_template("form.html", student=student, error=error)


@app.route("/delete/<int:id>", methods=["POST"])
def delete(id):
    query("DELETE FROM students WHERE id = ?", (id,))
    return redirect(url_for("index"))


if __name__ == "__main__":
    app.run(debug=True)