import os
import random
from flask import Flask, request, session, redirect, render_template_string

app = Flask(__name__)
app.secret_key = os.urandom(24)

PAGE = """
<!doctype html>
<title>Maths Quiz</title>
<meta name="viewport" content="width=device-width, initial-scale=1">
<style>
  body { font-family: Arial, sans-serif; background: #E6DEF7; color: #26203A; padding: 30px 16px; }
  .card { max-width: 420px; margin: auto; background: #FAF8FF; padding: 28px; border-radius: 16px; text-align: center; }
  h2 { color: #5B3E96; }
  .question { font-size: 40px; margin: 20px; }
  input { width: 100%; box-sizing: border-box; padding: 12px; border: 1px solid #B9A8E0; border-radius: 8px; }
  button { width: 100%; margin-top: 12px; padding: 12px; background: #5B3E96; color: white; border: 0; border-radius: 8px; }
</style>
<div class="card">
  <h2>Maths Quiz</h2>
  <p>Score: {{ score }} / {{ total }}</p>
  <div class="question">{{ question }} = ?</div>
  <form method="post">
    <input name="answer" type="number" required autofocus placeholder="Your answer">
    <button>Check</button>
  </form>
  <p><b>{{ message }}</b></p>
  <a href="/reset">Start again</a>
</div>
"""


def new_question():
    a, b = random.randint(1, 12), random.randint(1, 12)
    op = random.choice(["+", "-", "x"])
    if op == "-" and b > a:
        a, b = b, a
    answers = {"+": a + b, "-": a - b, "x": a * b}
    session["question"] = f"{a} {op} {b}"
    session["answer"] = answers[op]


@app.route("/", methods=["GET", "POST"])
def home():
    message = ""
    if "answer" not in session:
        session["score"] = 0
        session["total"] = 0
        new_question()
    elif request.method == "POST":
        session["total"] += 1
        if int(request.form["answer"]) == session["answer"]:
            session["score"] += 1
            message = "Correct! Well done."
        else:
            message = f"Wrong. {session['question']} = {session['answer']}"
        new_question()
    return render_template_string(PAGE, message=message, score=session["score"],
                                  total=session["total"], question=session["question"])


@app.route("/reset")
def reset():
    session.clear()
    return redirect("/")


if __name__ == "__main__":
    app.run(debug=True)