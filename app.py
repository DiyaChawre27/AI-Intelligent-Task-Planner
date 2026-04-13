from flask import Flask, render_template, request
from planner import generate_schedule

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    schedule = None

    if request.method == "POST":
        subject = request.form["subject"]
        units = int(request.form["units"])
        deadline = request.form["deadline"]
        hours = int(request.form["hours"])

        schedule = generate_schedule(subject, units, deadline, hours)

    return render_template("index.html", schedule=schedule)

if __name__ == "__main__":
    app.run(debug=True)