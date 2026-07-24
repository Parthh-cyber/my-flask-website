from flask import Flask,render_template, request
import sqlite3
import os

database_url = os.environ.get("DATABASE_URL")

app = Flask(__name__)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATABASE = os.path.join(BASE_DIR, "data.db")

# Create database
def init_db():
    conn = sqlite3.connect(DATABASE)
    c = conn.cursor()
    c.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            email TEXT,
            phone TEXT,
            password TEXT
        )
    """)
    conn.commit()
    conn.close()

init_db()

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/submit", methods=["POST"])
def submit():
    name = request.form["name"]
    email = request.form["email"]
    phone = request.form["phone"]
    password = request.form["password"]

    conn = sqlite3.connect("data.db")
    c = conn.cursor()
    c.execute(
        "INSERT INTO users(name,email,phone,password) VALUES(?,?,?,?)",
        (name, email, phone, password)
    )
    conn.commit()
    conn.close()

    return "<h2>Thank you! Your information has been submitted.</h2>"

@app.route("/admin")
def admin():
    password = request.args.get("password")

    if password != "parth123":
        return "Access Denied"

    conn = sqlite3.connect("data.db")
    c = conn.cursor()
    c.execute("SELECT * FROM users")
    rows = c.fetchall()
    conn.close()

    return render_template("admin.html", rows=rows)

if __name__ == "__main__":
    app.run(debug=True)