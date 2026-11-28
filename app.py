from flask import Flask, render_template, request, redirect, url_for, flash
import os
import sqlite3
from pathlib import Path

app = Flask(__name__)
app.secret_key = os.environ.get("FLASK_SECRET_KEY", "dev-only-key")
DB_PATH = Path(os.environ.get("DB_PATH", Path(__file__).with_name("new_address.db")))

def get_db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    with get_db() as db:
        db.execute("""
            CREATE TABLE IF NOT EXISTS enquiries (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                email TEXT NOT NULL,
                phone TEXT,
                interest TEXT,
                message TEXT NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/enquiry", methods=["POST"])
def enquiry():
    name = request.form.get("name", "").strip()
    email = request.form.get("email", "").strip()
    phone = request.form.get("phone", "").strip()
    interest = request.form.get("interest", "General enquiry").strip()
    message = request.form.get("message", "").strip()

    if not name or not email or not message:
        flash("Please complete your name, email and message.", "error")
        return redirect(url_for("home") + "#contact")

    with get_db() as db:
        db.execute(
            "INSERT INTO enquiries (name,email,phone,interest,message) VALUES (?,?,?,?,?)",
            (name, email, phone, interest, message)
        )
    flash("Thank you. Your enquiry has been received.", "success")
    return redirect(url_for("home") + "#contact")

@app.route("/health")
def health():
    return {"status": "ok", "app": "New Address"}

init_db()

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)
