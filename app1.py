from flask import Flask, render_template, request, redirect
import mysql.connector

app = Flask(__name__)

# -------------------------------
# Database Connection
# -------------------------------
db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",       # agar password hai to yaha likho
    database="taskdb"
)

# -------------------------------
# Home Page - Show Tasks + Filter
# -------------------------------
@app.route("/")
@app.route("/<status>")
def index(status="All"):
    cursor = db.cursor()
    if status == "Pending":
        cursor.execute("SELECT * FROM tasks WHERE status='Pending'")
    elif status == "Completed":
        cursor.execute("SELECT * FROM tasks WHERE status='Completed'")
    else:
        cursor.execute("SELECT * FROM tasks")
    tasks = cursor.fetchall()
    return render_template("index.html", tasks=tasks, selected=status)

# -------------------------------
# Add Task
# -------------------------------
@app.route("/add", methods=["POST"])
def add():
    title = request.form["title"]
    cursor = db.cursor()
    cursor.execute("INSERT INTO tasks (title, status) VALUES (%s, %s)", (title, "Pending"))
    db.commit()
    return redirect("/")

# -------------------------------
# Delete Task
# -------------------------------
@app.route("/delete/<int:id>")
def delete(id):
    cursor = db.cursor()
    cursor.execute("DELETE FROM tasks WHERE id=%s", (id,))
    db.commit()
    return redirect("/")

# -------------------------------
# Mark as Completed
# -------------------------------
@app.route("/complete/<int:id>")
def complete(id):
    cursor = db.cursor()
    cursor.execute("UPDATE tasks SET status=%s WHERE id=%s", ("Completed", id))
    db.commit()
    return redirect("/")

# -------------------------------
# Edit Task
# -------------------------------
@app.route("/edit/<int:id>", methods=["GET", "POST"])
def edit(id):
    cursor = db.cursor()
    if request.method == "POST":
        new_title = request.form["title"]
        cursor.execute("UPDATE tasks SET title=%s WHERE id=%s", (new_title, id))
        db.commit()
        return redirect("/")
    else:
        cursor.execute("SELECT * FROM tasks WHERE id=%s", (id,))
        task = cursor.fetchone()
        return render_template("edit.html", task=task)

# -------------------------------
# Run Flask App
# -------------------------------
if __name__ == "__main__":
    app.run(debug=True)