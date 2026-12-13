from flask import Flask, render_template

app = Flask(__name__)

PROJECTS = [
    {
        "title": "Crypto portfolio monitor bot",
        "link": "https://github.com/Noble-neon/first_bot_experiment",
        "tools": "python, aiogram, SQL",
        "description": "A bot that keeps track of a crypto portfolio. Profit, Loss, Estimation, Notifications and more.",
        "current": True,
    },
    {
        "title": "Expanding Solving Problems",
        "link": "https://github.com/Noble-neon/solving_problems",
        "tools": "python, algorithms",
        "description": "Adding more problems and solutions to the Solving Problems project.",
        "current": True,
    },
    {
        "title": "Solving Problems",
        "link": "https://github.com/Noble-neon/solving_problems",
        "tools": "python",
        "description": "Gathering and solving problems from various places: Codeforces, CSES, Codewars etc",
        "current": False,
    },
    {
        "title": "Alien Invasion",
        "link": "https://github.com/Noble-neon/alien_invasion",
        "tools": "python pygame",
        "description": "A small arcade game.",
        "current": False,
    },
    {
        "title": "Filter",
        "link": "https://github.com/Noble-neon/cs105-week-4_pointers/tree/main/filter-less",
        "tools": "pure C",
        "description": "Different filters for photos.",
        "current": False,
    },
    {
        "title": "Volume",
        "link": "https://github.com/Noble-neon/cs105-week-4_pointers/tree/main/",
        "tools": "pure C",
        "description": "Change the volume of sounds.",
        "current": False,
    },
    {
        "title": "AND MORE",
        "description": "Just not written here yet.",
        "current": False,
    },
]
@app.route("/")
def home():
    return render_template("index.html")

@app.route("/projects")
def projects():
    return render_template("projects.html", projects=PROJECTS)

@app.route("/contacts")
def contacts():
    return render_template("contacts.html")

@app.route("/about")
def about():
    return render_template("about.html")

if __name__ == "__main__":
    app.run(debug=True)