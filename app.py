
import json
from flask import Flask, render_template, request
app = Flask(__name__)

@app.route("/")
def beranda():
    return render_template("index.html")

@app.route("/lessons")
def lessons():
    with open("data/lesson_one.json", "r", encoding="utf-8") as file:
        lesson = json.load(file)

    return render_template("lessons.html", lesson=lesson)
@app.route("/about")
def about():
    return render_template("about.html")
@app.route("/exercises", methods=["GET", "POST"])
def exercises():
    with open("data/lesson_one.json", "r", encoding="utf-8") as file:
        lesson = json.load(file)

    exercises = lesson["exercise"]

    score = 0
    submitted = False

    if request.method == "POST":
        submitted = True

        for index, item in enumerate(exercises):
            answer = request.form.get(f"question_{index}")

            if answer == item["answer"]:
                score += 1

    return render_template(
        "exercises.html",
        exercises=exercises,
        score=score,
        submitted=submitted
    )

if __name__ == "__main__":
    app.run(debug=True)

