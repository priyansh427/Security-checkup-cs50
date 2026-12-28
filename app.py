import hashlib
import requests

from questions import QUESTIONS
from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

def pwned_count(password):
    digest = hashlib.sha1(password.encode()).hexdigest().upper()
    prefix, suffix = digest[:5], digest[5:]

    response = requests.get(f"https://api.pwnedpasswords.com/range/{prefix}", timeout=5)
    response.raise_for_status()

    for line in response.text.splitlines():
        found, count = line.split(":")
        if found == suffix:
            return int(count)
    return 0

@app.route("/")
def index():
    return render_template("index.html")


@app.route("/check", methods=["POST"])
def check():
    password = request.form.get("password", "")

    if len(password) < 8:
        return render_template("check.html", message="Password should be minimum 8 characters"), 400

    count = pwned_count(password)
    if count > 0:
        return render_template("check.html", message=f"found {count} times in breaches. Consider Changing it!")

    return render_template("check.html", message="Not found in known breaches. Way to go!")


@app.route("/quiz", methods=["GET", "POST"])
def quiz():
    return render_template("quiz.html", questions=QUESTIONS) 


@app.route("/check-answer")
def check_answer():
    for q in QUESTIONS:
        if q["id"] == request.args.get("id"):
            return jsonify(correct=request.args.get("choice") == q["answer"], why=q["why"])
    return jsonify(error="Unknown question"), 404