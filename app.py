import os
import sqlite3
from datetime import date
from functools import wraps

from flask import (Flask, flash, g, redirect, render_template, request,
                   session, url_for)

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", "change-this-secret")
DB_PATH = os.path.join(os.path.dirname(__file__), "bookings.db")
ADMIN_PASSWORD = os.environ.get("ADMIN_PASSWORD", "admin123")  # change it!

SERVICES = [
    {"id": "general", "name": "General service", "price": 899,
     "time": "3 hours",
     "desc": "Oil and filter change, chain clean and lube, brake and clutch check, tyre pressure, 20-point inspection."},
    {"id": "full", "name": "Full service", "price": 1999,
     "time": "6 hours",
     "desc": "Everything in General service plus carburettor/throttle body cleaning, spark plug, air filter and cable adjustment."},
    {"id": "brakes", "name": "Brake service", "price": 599,
     "time": "1.5 hours",
     "desc": "Pad inspection and replacement, disc check, brake fluid top-up and bleeding."},
    {"id": "tyres", "name": "Tyre and wheel care", "price": 499,
     "time": "1 hour",
     "desc": "Puncture repair, wheel balancing, alignment check and tyre swap."},
    {"id": "engine", "name": "Engine diagnostics", "price": 749,
     "time": "2 hours",
     "desc": "Scanner and compression check, noise and smoke diagnosis with a written report."},
    {"id": "wash", "name": "Wash and polish", "price": 399,
     "time": "1 hour",
     "desc": "Foam wash, chain degrease, tank and body polish."},
]
SERVICE_NAMES = {s["id"]: s["name"] for s in SERVICES}


# ---------- database ----------
def get_db():
    if "db" not in g:
        g.db = sqlite3.connect(DB_PATH)
        g.db.row_factory = sqlite3.Row
    return g.db


@app.teardown_appcontext
def close_db(_):
    db = g.pop("db", None)
    if db:
        db.close()


def init_db():
    with sqlite3.connect(DB_PATH) as db:
        db.execute("""CREATE TABLE IF NOT EXISTS bookings (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            phone TEXT NOT NULL,
            bike_model TEXT NOT NULL,
            reg_no TEXT,
            service TEXT NOT NULL,
            service_date TEXT NOT NULL,
            notes TEXT,
            status TEXT NOT NULL DEFAULT 'Pending',
            created_at TEXT DEFAULT CURRENT_TIMESTAMP)""")


# ---------- public pages ----------
@app.route("/")
def home():
    return render_template("index.html", services=SERVICES)


@app.route("/book", methods=["GET", "POST"])
def book():
    if request.method == "POST":
        f = request.form
        name, phone = f.get("name", "").strip(), f.get("phone", "").strip()
        bike, reg = f.get("bike_model", "").strip(), f.get("reg_no", "").strip().upper()
        service, day = f.get("service", ""), f.get("service_date", "")
        notes = f.get("notes", "").strip()

        errors = []
        if len(name) < 2:
            errors.append("Enter your name.")
        if not (phone.isdigit() and len(phone) == 10):
            errors.append("Enter a 10-digit mobile number.")
        if not bike:
            errors.append("Enter your bike model.")
        if service not in SERVICE_NAMES:
            errors.append("Choose a service.")
        if not day or day < date.today().isoformat():
            errors.append("Choose today or a future date.")

        if errors:
            for e in errors:
                flash(e, "error")
            return render_template("book.html", services=SERVICES, form=f,
                                   today=date.today().isoformat())

        db = get_db()
        cur = db.execute(
            "INSERT INTO bookings (name, phone, bike_model, reg_no, service, service_date, notes)"
            " VALUES (?,?,?,?,?,?,?)",
            (name, phone, bike, reg, service, day, notes))
        db.commit()
        return redirect(url_for("confirmation", booking_id=cur.lastrowid))

    return render_template("book.html", services=SERVICES, form={},
                           today=date.today().isoformat(),
                           selected=request.args.get("service", ""))


@app.route("/confirmation/<int:booking_id>")
def confirmation(booking_id):
    row = get_db().execute("SELECT * FROM bookings WHERE id=?", (booking_id,)).fetchone()
    if not row:
        return redirect(url_for("home"))
    return render_template("confirmation.html", b=row, names=SERVICE_NAMES)


@app.route("/track", methods=["GET", "POST"])
def track():
    rows = None
    if request.method == "POST":
        phone = request.form.get("phone", "").strip()
        rows = get_db().execute(
            "SELECT * FROM bookings WHERE phone=? ORDER BY id DESC", (phone,)).fetchall()
    return render_template("track.html", rows=rows, names=SERVICE_NAMES)


# ---------- admin ----------
def admin_required(fn):
    @wraps(fn)
    def wrapper(*a, **kw):
        if not session.get("admin"):
            return redirect(url_for("login"))
        return fn(*a, **kw)
    return wrapper


@app.route("/admin/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        if request.form.get("password") == ADMIN_PASSWORD:
            session["admin"] = True
            return redirect(url_for("admin"))
        flash("Wrong password.", "error")
    return render_template("login.html")


@app.route("/admin/logout")
def logout():
    session.clear()
    return redirect(url_for("home"))


@app.route("/admin")
@admin_required
def admin():
    rows = get_db().execute(
        "SELECT * FROM bookings ORDER BY service_date, id DESC").fetchall()
    return render_template("admin.html", rows=rows, names=SERVICE_NAMES)


@app.route("/admin/status/<int:booking_id>", methods=["POST"])
@admin_required
def set_status(booking_id):
    status = request.form.get("status")
    if status in ("Pending", "In progress", "Ready", "Delivered", "Cancelled"):
        db = get_db()
        db.execute("UPDATE bookings SET status=? WHERE id=?", (status, booking_id))
        db.commit()
    return redirect(url_for("admin"))


init_db()

if __name__ == "__main__":
    app.run(debug=True)
