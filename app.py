from flask import Flask, render_template, request, redirect, url_for
import random

app = Flask(__name__)

foods = [
    "🍜 ラーメン",
    "🍛 カレー",
    "🍔 ハンバーガー",
    "🍣 寿司"
]


@app.route("/")
def index():
    spin = request.args.get("spin")
    result = random.choice(foods) if spin and foods else None
    return render_template("index.html", result=result, foods=foods)


@app.route("/add", methods=["POST"])
def add_food():
    food = request.form.get("food", "").strip()
    if food:
        foods.append(food)
    return redirect(url_for("index"))


@app.route("/delete/<int:index>", methods=["POST"])
def delete_food(index):
    if 0 <= index < len(foods):
        foods.pop(index)
    return redirect(url_for("index"))


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
