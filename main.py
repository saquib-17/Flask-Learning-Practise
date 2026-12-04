from flask import Flask, request, render_template

app = Flask(__name__)

# @app.route('/')
# def home():
#     return "Hello, Flask!"

# Jinja2
@app.route("/")
def home():
    name = "Mohammed Saquib"
    courses = ["Python", "Flask", "DSA"]
    age = 21
    student = {
        "city" : "Bangalore",
        "course" : "MCA",
        "Sem" : 1
    }
    return render_template("index.html", name=name, courses=courses, age = age, student = student)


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


@app.route("/login")
def login():
    is_logged_in = True
    name = "Saquib"
    marks = 50
    return render_template("login.html", loggedin=is_logged_in, name= name, marks=marks)




if __name__ == '__main__':
    app.run(debug=True)