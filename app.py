from flask import Flask, render_template
from data.commands import COMMANDS_DATA

app = Flask(__name__)


@app.route("/")
def index():
    return render_template("index.html", active_page="index")


@app.route("/commands")
def commands():
    return render_template(
        "commands.html",
        active_page="commands",
        commands=COMMANDS_DATA,
    )


@app.route("/applications")
def applications():
    return render_template("applications.html", active_page="applications")


@app.route("/academic")
def academic():
    return render_template("academic.html", active_page="academic")


if __name__ == "__main__":
    app.run(debug=True)
