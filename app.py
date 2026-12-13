import re
import secrets
from flask import Flask
from flask import abort, flash, make_response, redirect, render_template, request, session
import markupsafe
import announcements
import config
import users

app = Flask(__name__)
app.secret_key = config.secret_key


def check_login():
    if "user_id" not in session:
        abort(403)


def check_csrf():
    if "csrf_token" not in request.form:
        abort(403)
    if request.form["csrf_token"] != session["csrf_token"]:
        abort(403)

@app.template_filter()
def show_lines(content):
    content = str(markupsafe.escape(content))
    content = content.replace("\n", "<br />")
    return markupsafe.Markup(content)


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
    query = request.args.get("query", "").strip()
    results = announcements.find_announcements(query) if query else []
    return render_template("find_announcement.html", query=query, results=results)


@app.route("/page/<int:announcement_id>")
def show_announcement(announcement_id):
    announcement = announcements.get_announcement(announcement_id)
    if not announcement:
        abort(404)
    classes = announcements.get_classes(announcement_id)
    checkins = announcements.get_checkins(announcement_id)
    images = announcements.get_images(announcement_id)
    user_checked_in = False
    if "user_id" in session:
        user_checked_in = announcements.has_checked_in(announcement_id, session["user_id"])
    return render_template(
        "show_announcement.html",
        announcement=announcement,
        classes=classes,
        checkins=checkins,
        user_checked_in=user_checked_in,
        images=images
    )


@app.route("/image/<int:image_id>")
def show_image(image_id):
    image = announcements.get_image(image_id)
    if not image:
        abort(404)

    response = make_response(bytes(image))
    response.headers.set("Content-Type", "image/png")
    return response


@app.route("/images/<int:announcement_id>")
def edit_images(announcement_id):
    check_login()
    announcement = announcements.get_announcement(announcement_id)
    if not announcement:
        abort(404)
    if announcement["user_id"] != session["user_id"]:
        abort(403)

    images = announcements.get_images(announcement_id)

    return render_template("images.html", announcement=announcement, images=images)


@app.route("/add_image", methods=["POST"])
def add_image():
    check_login()
    check_csrf()

    announcement_id = request.form["announcement_id"]
    announcement = announcements.get_announcement(announcement_id)
    if not announcement:
        abort(404)
    if announcement["user_id"] != session["user_id"]:
        abort(403)

    file = request.files["image"]
    if not file.filename.endswith(".png"):
        return "VIRHE: väärä tiedostomuoto"

    image = file.read()
    if len(image) > 100 * 1024:
        return "VIRHE: liian suuri kuva"

    announcements.add_image(announcement_id, image)
    return redirect("/page/" + str(announcement_id))


@app.route("/remove_images", methods=["POST"])
def remove_images():
    check_login()
    check_csrf()

    announcement_id = request.form["announcement_id"]
    announcement = announcements.get_announcement(announcement_id)
    if not announcement:
        abort(404)
    if announcement["user_id"] != session["user_id"]:
        abort(403)

    for image_id in request.form.getlist("image_id"):
        announcements.remove_image(announcement_id, image_id)

    return redirect("/page/" + str(announcement_id))


@app.route("/new_announcement")
def new_item():
    check_login()
    classes = announcements.get_all_classes()
    return render_template("new_announcement.html", classes=classes)


@app.route("/create_announcement", methods=["POST"])
def create_announcement():
    check_login()
    check_csrf()

    title = request.form.get("title", "").strip()
    if not title or len(title) > 50:
        flash("VIRHE: Otsikon on oltava 1-50 merkkiä pitkä (pelkät välilyönnit eivät kelpaa).")
        return redirect("/new_announcement")

    description = request.form.get("description", "").strip()
    if not description or len(description) > 1000:
        flash("VIRHE: Kuvauksen on oltava 1-1000 merkkiä pitkä (pelkät välilyönnit eivät kelpaa).")
        return redirect("/new_announcement")

    vähimmäismäärä = request.form.get("vähimmäismäärä", "").strip()
    if not re.search("^([89]|1[0-9]|20)$", vähimmäismäärä):
        flash("VIRHE: Pelaajien vähimmäismäärän on oltava kokonaisluku väliltä 8-20.")
        return redirect("/new_announcement")

    all_classes = announcements.get_all_classes()
    classes = []
    for entry in request.form.getlist("classes"):
        if entry:
            parts = entry.split(":", 1)
            if len(parts) != 2 or parts[0] not in all_classes or parts[1] not in all_classes[parts[0]]:
                flash("VIRHE: Virheellinen luokkavalinta.")
                return redirect("/new_announcement")
            classes.append((parts[0], parts[1]))

    user_id = session["user_id"]
    announcement_id = announcements.add_announcement(title, description, vähimmäismäärä, user_id, classes)
    flash("Ilmoitus luotu onnistuneesti!")
    return redirect("/page/" + str(announcement_id))


@app.route("/create_checkin", methods=["POST"])
def create_checkin():
    check_login()
    check_csrf()

    announcement_id = request.form.get("announcement_id", "")
    announcement = announcements.get_announcement(announcement_id)
    if not announcement:
        abort(404)

    amount = request.form.get("amount", "").strip()
    if not re.search("^[12]$", amount):
        flash("VIRHE: Ilmoittautumismäärän on oltava 1 tai 2.")
        return redirect(f"/page/{announcement_id}")

    user_id = session["user_id"]
    if announcements.has_checked_in(announcement_id, user_id):
        flash("VIRHE: Olet jo ilmoittautunut tähän vuoroon.")
        return redirect(f"/page/{announcement_id}")

    announcements.add_checkin(announcement_id, user_id, amount)
    flash("Ilmoittautuminen tallennettu!")
    return redirect(f"/page/{announcement_id}")


@app.route("/edit_announcement/<int:announcement_id>")
def edit_announcement(announcement_id):
    check_login()
    announcement = announcements.get_announcement(announcement_id)
    if not announcement:
        abort(404)
    if announcement["user_id"] != session["user_id"]:
        abort(403)

    all_classes = announcements.get_all_classes()
    classes = {my_class: "" for my_class in all_classes}
    for entry in announcements.get_classes(announcement_id):
        classes[entry["title"]] = entry["value"]

    return render_template(
        "edit_announcement.html",
        announcement=announcement,
        classes=classes,
        all_classes=all_classes,
    )


@app.route("/update_announcement", methods=["POST"])
def update_announcement():
    check_login()
    check_csrf()

    announcement_id = request.form.get("announcement_id", "")
    announcement = announcements.get_announcement(announcement_id)
    if not announcement:
        abort(404)
    if announcement["user_id"] != session["user_id"]:
        abort(403)

    title = request.form.get("title", "").strip()
    if not title or len(title) > 50:
        flash("VIRHE: Otsikon on oltava 1-50 merkkiä pitkä.")
        return redirect(f"/edit_announcement/{announcement_id}")

    description = request.form.get("description", "").strip()
    if not description or len(description) > 1000:
        flash("VIRHE: Kuvauksen on oltava 1-1000 merkkiä pitkä.")
        return redirect(f"/edit_announcement/{announcement_id}")

    vähimmäismäärä = request.form.get("vähimmäismäärä", "").strip()
    if not re.search("^([89]|1[0-9]|20)$", vähimmäismäärä):
        flash("VIRHE: Pelaajien vähimmäismäärän on oltava kokonaisluku väliltä 8-20.")
        return redirect(f"/edit_announcement/{announcement_id}")

    all_classes = announcements.get_all_classes()
    classes = []
    for entry in request.form.getlist("classes"):
        if entry:
            parts = entry.split(":", 1)
            if len(parts) != 2 or parts[0] not in all_classes or parts[1] not in all_classes[parts[0]]:
                flash("VIRHE: Virheellinen luokkavalinta.")
                return redirect(f"/edit_announcement/{announcement_id}")
            classes.append((parts[0], parts[1]))

    announcements.update_announcement(announcement_id, title, description, vähimmäismäärä, classes)
    flash("Ilmoitus päivitetty!")
    return redirect(f"/page/{announcement_id}")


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

    check_csrf()
    if "remove" in request.form:
        announcements.remove_announcement(announcement_id)
        flash("Ilmoitus poistettu.")
        return redirect("/")
    return redirect(f"/page/{announcement_id}")


@app.route("/register")
def register():
    if "user_id" in session:
        return redirect("/")
    return render_template("register.html")


@app.route("/create", methods=["POST"])
def create():
    if "user_id" in session:
        return redirect("/")

    username = request.form.get("username", "").strip()
    password1 = request.form.get("password1", "")
    password2 = request.form.get("password2", "")

    if not username or len(username) > 30:
        flash("VIRHE: Käyttäjätunnuksen on oltava 1-30 merkkiä pitkä (pelkät välilyönnit eivät kelpaa).")
        return redirect("/register")

    if len(password1) < 4:
        flash("VIRHE: Salasanan on oltava vähintään 4 merkkiä pitkä.")
        return redirect("/register")

    if password1 != password2:
        flash("VIRHE: Salasanat eivät täsmää.")
        return redirect("/register")

    if not users.create_user(username, password1):
        flash("VIRHE: Käyttäjätunnus on jo varattu.")
        return redirect("/register")

    flash("Tunnus luotu onnistuneesti! Voit nyt kirjautua sisään.")
    return redirect("/login")


@app.route("/login", methods=["GET", "POST"])
def login():
    if "user_id" in session:
        return redirect("/")

    if request.method == "GET":
        return render_template("login.html")

    username = request.form.get("username", "").strip()
    password = request.form.get("password", "")

    if not username or not password:
        flash("VIRHE: Syötä sekä tunnus että salasana.")
        return redirect("/login")

    user_id = users.check_login(username, password)
    if user_id:
        session["user_id"] = user_id
        session["username"] = username
        session["csrf_token"] = secrets.token_hex(16)
        flash(f"Tervetuloa, {username}!")
        return redirect("/")

    flash("VIRHE: Väärä tunnus tai salasana.")
    return redirect("/login")


@app.route("/logout")
def logout():
    session.clear()
    flash("Olet kirjautunut ulos.")
    return redirect("/")