import smtplib
from email.message import EmailMessage
from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)

def get_db():
    return sqlite3.connect("feedback.db")

@app.route("/", methods=["GET", "POST"])
@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        name = request.form["name"]
        email = request.form["email"]
        rating = request.form["rating"]
        message = request.form["message"]

        db = get_db()
        c = db.cursor()
        c.execute("""
            CREATE TABLE IF NOT EXISTS feedback (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT,
                email TEXT,
                rating INTEGER,
                message TEXT
            )
        """)
        c.execute(
            "INSERT INTO feedback (name, email, rating, message) VALUES (?, ?, ?, ?)",
            (name, email, rating, message)
        )
        db.commit()
        db.close()

        return redirect("/thank-you")

    return render_template("index.html")

    c.execute(
    "INSERT INTO feedback (name, email, rating, message) VALUES (?, ?, ?, ?)",
    (name, email, rating, message)
)
    db.commit()
    db.close()
    return redirect("/")

    return render_template("index.html")

@app.route("/admin")
def admin():
    db = get_db()
    c = db.cursor()
    c.execute("SELECT * FROM feedback")
    data = c.fetchall()
    db.close()
    return render_template("admin.html", feedback=data)


@app.route("/submit", methods=["POST"])
def submit():
    # Grab form data from the form
    name = request.form.get("name")
    email = request.form.get("email")
    rating = request.form.get("rating")
    message = request.form.get("message")
    
    # You can save this to a database here (sqlite3, etc.)
    
    # Redirect to the thank-you page
    return redirect("/thank-you")
@app.route("/thank-you")
def thank_you():
    return render_template("thankyou.html")
app.run(debug=True)

