from flask import Flask
from flask import abort, redirect, render_template, request, session
from werkzeug.security import check_password_hash, generate_password_hash
import config
import db
import sqlite3
import announcements
import re
import users
import secrets

app = Flask(__name__)
app.secret_key = config.secret_key

def check_login():
    if "user_id" not in session:
        abort(403)

def check_csrf():
    if "csrf_token" not in request.form or request.form["csrf_token"] != session["csrf_token"]:
        abort(403)


@app.route("/")
def index():
    all_announcements = announcements.get_announcements()
    return render_template("index.html", announcements=all_announcements)

@app.route("/user/<int:user_id>")
def show_user(user_id):
    user = users.get_user(user_id)
    if not user:
        abort(404)
    user_announcements = announcements.get_user_announcements(user_id)
    return render_template("show_users.html", user=user, announcements=user_announcements)

@app.route("/find_announcement")
def find_announcement():
    query = request.args.get("query")
    if query:
        results = announcements.find_announcements(query)
    if not query:
        query = ""
        results = []
    return render_template("find_announcement.html", query=query, results=results)

@app.route("/page/<int:announcement_id>")
def show_announcement(announcement_id):
    announcement = announcements.get_announcement(announcement_id)
    if not announcement:
        abort(404)
    classes = announcements.get_classes(announcement_id)
    checkins = announcements.get_checkins(announcement_id)
    return render_template("show_announcement.html", announcement=announcement, classes=classes, checkins=checkins)

@app.route("/new_announcement")
def new_item():
    check_login()
    classes = announcements.get_all_classes()
    return render_template("new_announcement.html", classes=classes)

@app.route("/create_announcement", methods=["POST"])
def create_announcement():
    check_login()
    check_csrf()
    title = request.form["title"]
    if not title or len(title) > 50:
        abort(403)
    description = request.form["description"]
    if not description or len(description) > 1000:
        abort(403)
    vähimmäismäärä = request.form["vähimmäismäärä"]
    if not re.search("^([1-9]|1[0-9]|20)$", vähimmäismäärä):
        abort(403)
    user_id = session["user_id"]

    classes = []
    for entry in request.form.getlist("classes"):
        if entry:
            parts = entry.split(":")
            classes.append((parts[0], parts[1]))

    announcements.add_announcement(title, description, vähimmäismäärä, user_id, classes)

    return redirect("/")

@app.route("/create_checkin", methods=["POST"])
def create_checkin():
    check_login()
    check_csrf()

    amount = request.form["amount"]
    if not re.search("^[12]$", amount):
        abort(403)
    announcement_id = request.form["announcement_id"]
    announcement = announcements.get_announcement(announcement_id)
    if not announcement:
        abort(403)
    user_id = session["user_id"]

    if announcements.has_checked_in(announcement_id, user_id):
        abort(403)

    announcements.add_checkin(announcement_id, user_id, amount)

    return redirect("/page/" + str(announcement_id))


@app.route("/edit_announcement/<int:announcement_id>")
def edit_announcement(announcement_id):
    check_login()
    announcement = announcements.get_announcement(announcement_id)
    if not announcement:
        abort(404)
    if announcement["user_id"] != session["user_id"]:
        abort(403)
    all_classes = announcements.get_all_classes()
    classes = {}
    for my_class in all_classes:
        classes[my_class] = ""
    for entry in announcements.get_classes(announcement_id):
        classes[entry["title"]] = entry["value"]
    return render_template("edit_announcement.html", announcement=announcement, classes=classes, all_classes=all_classes)

@app.route("/update_announcement", methods=["POST"])
def update_announcement():
    check_login()
    check_csrf()
    announcement_id = request.form["announcement_id"]
    announcement = announcements.get_announcement(announcement_id)
    if not announcement:
        abort(404)
    if announcement["user_id"] != session["user_id"]:
        abort(403)
    title = request.form["title"]
    if not title or len(title) > 50:
        abort(403)
    description = request.form["description"]
    if not description or len(description) > 1000:
        abort(403)

    all_classes = announcements.get_all_classes()

    classes = []
    for entry in request.form.getlist("classes"):
         if entry:
            parts = entry.split(":")
            if parts[0] not in all_classes:
                     abort(403)
                     if parts[1] not in all_classes[parts[0]]:
                         abort(403)
            classes.append((parts[0], parts[1]))

    vähimmäismäärä = request.form["vähimmäismäärä"]

    announcements.update_announcement(announcement_id, title, description, vähimmäismäärä, classes)

    return redirect("/page/" + str(announcement_id))

@app.route("/remove_announcement/<int:announcement_id>", methods=["GET", "POST"])
def remove_announcement(announcement_id):
    check_login()
    announcement = announcements.get_announcement(announcement_id)
    if not announcement:
        abort(404)
    if announcement["user_id"] != session["user_id"]:
        abort(403)

    if request.method == "GET":
        return render_template("remove_announcement.html", announcement=announcement)

    if request.method == "POST":
        check_csrf()
        if "remove" in request.form:
            announcements.remove_announcement(announcement_id)
            return redirect("/")
        else:
            return redirect("/page/" + str(announcement_id))



@app.route("/register")
def register():
    return render_template("register.html")

@app.route("/create", methods=["POST"])
def create():
    username = request.form["username"]
    password1 = request.form["password1"]
    password2 = request.form["password2"]
    if password1 != password2:
        return "VIRHE: salasanat eivät ole samat"

    try:
        users.create_user(username, password1)
        return redirect("/login")
    except sqlite3.IntegrityError:
        return "VIRHE: tunnus on jo varattu"


@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "GET":
        return render_template("login.html")

    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        user_id = users.check_login(username, password)
        if user_id:
            session["user_id"] = user_id
            session["username"] = username
            session["csrf_token"] = secrets.token_hex(16)
            return redirect("/")
        else:
            return "VIRHE: väärä tunnus tai salasana"

@app.route("/logout")
def logout():
    if "user_id" in session:
     del session["user_id"]
     del session["username"]
    return redirect("/")
