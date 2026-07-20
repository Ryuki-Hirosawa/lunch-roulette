from pathlib import Path
import random
import sqlite3

from flask import Flask, redirect, render_template, request, url_for

app = Flask(__name__)
DB_PATH = Path("data/lunch.db")
DEFAULT_FOODS = [
    ("🍜 ラーメン", 900),
    ("🍛 カレー", 700),
    ("🍔 ハンバーガー", 600),
    ("🍣 寿司", 1200),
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
                name TEXT NOT NULL UNIQUE,
                price INTEGER NOT NULL DEFAULT 1000 CHECK (price >= 0)
            )
            """
        )

        columns = {
            row["name"]
            for row in connection.execute("PRAGMA table_info(foods)").fetchall()
        }
        if "price" not in columns:
            connection.execute(
                "ALTER TABLE foods ADD COLUMN price INTEGER NOT NULL DEFAULT 1000"
            )

        default_prices = {
            "🍜 ラーメン": 900,
            "🍛 カレー": 700,
            "🍔 ハンバーガー": 600,
            "🍣 寿司": 1200,
        }
        for name, price in default_prices.items():
            connection.execute(
                "UPDATE foods SET price = ? WHERE name = ? AND price = 1000",
                (price, name),
            )

        count = connection.execute("SELECT COUNT(*) FROM foods").fetchone()[0]
        if count == 0:
            connection.executemany(
                "INSERT INTO foods (name, price) VALUES (?, ?)",
                DEFAULT_FOODS,
            )


@app.route("/")
def index():
    budget = request.args.get("budget", default=1000, type=int)
    budget = max(500, min(budget, 5000))
    spin = request.args.get("spin")

    with get_db() as connection:
        foods = connection.execute(
            "SELECT id, name, price FROM foods ORDER BY id"
        ).fetchall()
        eligible_foods = connection.execute(
            """
            SELECT id, name, price
            FROM foods
            WHERE price <= ?
            ORDER BY id
            """,
            (budget,),
        ).fetchall()

    selected = random.choice(eligible_foods) if spin and eligible_foods else None
    no_match = bool(spin) and not eligible_foods

    return render_template(
        "index.html",
        foods=foods,
        result=selected,
        budget=budget,
        no_match=no_match,
    )


@app.route("/add", methods=["POST"])
def add_food():
    food = request.form.get("food", "").strip()
    price_text = request.form.get("price", "").strip()

    try:
        price = int(price_text)
    except ValueError:
        price = -1

    if food and price >= 0:
        with get_db() as connection:
            connection.execute(
                "INSERT OR IGNORE INTO foods (name, price) VALUES (?, ?)",
                (food, price),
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
