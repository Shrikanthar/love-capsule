from flask import Flask, render_template, request, redirect, url_for, flash
import sqlite3, os, uuid, datetime
from dataclasses import dataclass
from dotenv import load_dotenv

load_dotenv()

DB_PATH = os.path.join(os.path.dirname(__file__), "database.db")

def get_db():
    conn = sqlite3.connect(DB_PATH, detect_types=sqlite3.PARSE_DECLTYPES | sqlite3.PARSE_COLNAMES)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    with get_db() as conn:
        conn.execute(
            '''CREATE TABLE IF NOT EXISTS notes (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                token TEXT UNIQUE NOT NULL,
                to_name TEXT,
                from_name TEXT,
                title TEXT NOT NULL,
                message TEXT NOT NULL,
                reveal_at TEXT NOT NULL,
                created_at TEXT NOT NULL,
                emoji TEXT,
                theme TEXT
            )'''
        )

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", os.urandom(24))

init_db()

def now_utc():
    # store/compare in UTC
    return datetime.datetime.utcnow()

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/new", methods=["GET", "POST"])
def new_note():
    if request.method == "POST":
        to_name = request.form.get("to_name", "").strip()
        from_name = request.form.get("from_name", os.environ.get("AUTHOR_NAME", "Someone who loves you")).strip()
        title = request.form.get("title", "").strip()
        message = request.form.get("message", "").strip()
        reveal_at_str = request.form.get("reveal_at", "").strip()
        emoji = request.form.get("emoji", "💖")
        theme = request.form.get("theme", "rose")
        if not title or not message or not reveal_at_str:
            flash("Please fill in the title, message, and reveal time.", "error")
            return redirect(url_for("new_note"))
        try:
            # HTML datetime-local is local; convert to UTC for storage
            reveal_at_local = datetime.datetime.fromisoformat(reveal_at_str)
            # naive: assume local time is already what the user wants; store as ISO string
            reveal_at_iso = reveal_at_local.isoformat()
        except Exception:
            flash("Invalid date/time format.", "error")
            return redirect(url_for("new_note"))

        token = uuid.uuid4().hex
        created_at = now_utc().isoformat()

        with get_db() as conn:
            conn.execute(
                "INSERT INTO notes (token, to_name, from_name, title, message, reveal_at, created_at, emoji, theme) VALUES (?,?,?,?,?,?,?,?,?)",
                (token, to_name, from_name, title, message, reveal_at_iso, created_at, emoji, theme)
            )
        return redirect(url_for("view_note", token=token))

    default_author = os.environ.get("AUTHOR_NAME", "Someone who loves you")
    return render_template("new_note.html", default_author=default_author)

@app.route("/list")
def list_notes():
    with get_db() as conn:
        rows = conn.execute("SELECT token, title, reveal_at, created_at FROM notes ORDER BY created_at DESC").fetchall()
    return render_template("list.html", notes=rows)

@app.route("/n/<token>")
def view_note(token):
    with get_db() as conn:
        row = conn.execute("SELECT * FROM notes WHERE token = ?", (token,)).fetchone()
    if not row:
        flash("Sorry, this note doesn't exist.", "error")
        return redirect(url_for("index"))

    try:
        reveal_at = datetime.datetime.fromisoformat(row["reveal_at"])
    except Exception:
        reveal_at = now_utc()

    now = now_utc()
    # Allow reveal if current UTC >= stored timestamp (treated as naive)
    is_revealed = now >= reveal_at

    return render_template("view_note.html", note=row, is_revealed=is_revealed, now_iso=now.isoformat())

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=False)