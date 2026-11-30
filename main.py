from flask import Flask, request, render_template

app = Flask(__name__)

# @app.route('/')
# def home():
#     return "Hello, Flask!"

# Jinja2
@app.route("/")
def home():
    return render_template("index.html")


@app.route("/about")
def about():
    return "Learning Flask from the sratch"

# Dynamic routing
@app.route("/student/<name>")
def studentName(name):
    return f"Welcome to Flask Learning , {name.upper()}"

@app.route("/studentid/<int:id>")
def studentId(id) :
    return f"Student Id : {id}"

# Query Parameter
@app.route("/search")
def search() :
    name = request.args.get("name")
    return f"Hello , {name}"

if __name__ == '__main__':
    app.run(debug=True)