from pathlib import Path
import random
import sqlite3

from flask import Flask, redirect, render_template, request, url_for

app = Flask(__name__)
DB_PATH = Path("data/lunch.db")
DEFAULT_FOODS = [
    "🍜 ラーメン",
    "🍛 カレー",
    "🍔 ハンバーガー",
    "🍣 寿司",
]


def get_db():
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    connection = sqlite3.connect(DB_PATH)
    connection.row_factory = sqlite3.Row
    return connection


def init_db():
    with get_db() as connection:
        connection.execute(
            """
            CREATE TABLE IF NOT EXISTS foods (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL UNIQUE
            )
            """
        )
        count = connection.execute("SELECT COUNT(*) FROM foods").fetchone()[0]
        if count == 0:
            connection.executemany(
                "INSERT INTO foods (name) VALUES (?)",
                [(food,) for food in DEFAULT_FOODS],
            )


@app.route("/")
def index():
    with get_db() as connection:
        foods = connection.execute(
            "SELECT id, name FROM foods ORDER BY id"
        ).fetchall()

    result = random.choice(foods)["name"] if request.args.get("spin") and foods else None
    return render_template("index.html", result=result, foods=foods)


@app.route("/add", methods=["POST"])
def add_food():
    food = request.form.get("food", "").strip()
    if food:
        with get_db() as connection:
            connection.execute(
                "INSERT OR IGNORE INTO foods (name) VALUES (?)",
                (food,),
            )
    return redirect(url_for("index"))


@app.route("/delete/<int:food_id>", methods=["POST"])
def delete_food(food_id):
    with get_db() as connection:
        connection.execute("DELETE FROM foods WHERE id = ?", (food_id,))
    return redirect(url_for("index"))


init_db()

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
