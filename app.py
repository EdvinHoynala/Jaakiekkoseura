"""Main Flask application for the ice hockey club announcement service."""

import math
import secrets
import sqlite3
from flask import Flask, abort, flash, make_response, redirect, render_template, request, session
import markupsafe

import announcements
import config
import users

app = Flask(__name__)
app.secret_key = config.SECRET_KEY


@app.template_filter()
def show_lines(content):
    """Convert newlines in text content into HTML line breaks safely."""
    content = str(markupsafe.escape(content))
    content = content.replace("\n", "<br />")
    return markupsafe.Markup(content)


def check_csrf():
    """Verify that the submitted CSRF token matches the session token."""
    if "csrf_token" not in request.form:
        abort(403)
    if request.form["csrf_token"] != session.get("csrf_token"):
        abort(403)


def require_login():
    """Abort with 403 if no user is currently logged in."""
    if "user_id" not in session:
        abort(403)


def parse_classes(all_classes):
    """Extract and validate selected classification pairs from form data."""
    selected = []
    for entry in request.form.getlist("classes"):
        if entry:
            class_title, class_value = entry.split(":")
            if class_title not in all_classes:
                abort(403)
            if class_value not in all_classes[class_title]:
                abort(403)
            selected.append((class_title, class_value))
    return selected


@app.route("/")
@app.route("/<int:page>")
def index(page=1):
    """Render the front page listing paginated announcements."""
    page_size = 10
    announcement_count = announcements.announcement_count()
    page_count = math.ceil(announcement_count / page_size)
    page_count = max(page_count, 1)

    if page < 1:
        return redirect("/1")
    if page > page_count:
        return redirect("/" + str(page_count))

    all_announcements = announcements.get_announcements(page, page_size)
    return render_template(
        "index.html",
        page=page,
        page_count=page_count,
        announcements=all_announcements,
    )


@app.route("/page/<int:announcement_id>")
def show_announcement(announcement_id):
    """Render the detail page for a single announcement."""
    announcement = announcements.get_announcement(announcement_id)
    if not announcement:
        abort(404)
    classes = announcements.get_classes(announcement_id)
    checkins = announcements.get_checkins(announcement_id)
    images = announcements.get_images(announcement_id)
    return render_template(
        "show_announcement.html",
        announcement=announcement,
        classes=classes,
        checkins=checkins,
        images=images,
    )


@app.route("/new_announcement")
def new_announcement():
    """Render the form for creating a new announcement."""
    require_login()
    all_classes = announcements.get_all_classes()
    return render_template(
        "new_announcement.html",
        classes=all_classes,
        selected_classes={},
        title="",
        description="",
        min_players="",
    )


@app.route("/create_announcement", methods=["POST"])
def create_announcement():
    """Validate and save a new announcement, preserving input on error."""
    require_login()
    check_csrf()

    title = request.form["title"].strip()
    description = request.form["description"].strip()
    min_players_raw = request.form["min_players"].strip()
    all_classes = announcements.get_all_classes()
    selected_classes = parse_classes(all_classes)

    error = None
    min_players = 0
    if not title or len(title) > 50:
        error = "VIRHE: Otsikon on oltava 1-50 merkkiä pitkä."
    elif not description or len(description) > 1000:
        error = "VIRHE: Kuvauksen on oltava 1-1000 merkkiä pitkä."
    elif not min_players_raw.isdigit() or not 8 <= int(min_players_raw) <= 20:
        error = "VIRHE: Pelaajien vähimmäismäärän on oltava kokonaisluku väliltä 8-20."
    else:
        min_players = int(min_players_raw)

    if error:
        flash(error)
        return render_template(
            "new_announcement.html",
            classes=all_classes,
            selected_classes=dict(selected_classes),
            title=title,
            description=description,
            min_players=min_players_raw,
        )

    user_id = session["user_id"]
    announcements.add_announcement(title, description, min_players, user_id, selected_classes)
    flash("Ilmoitus on luotu!")
    return redirect("/")


@app.route("/create_checkin", methods=["POST"])
def create_checkin():
    """Register a player checkin (max 2 players total per user) for an announcement."""
    require_login()
    check_csrf()

    announcement_id = request.form["announcement_id"]
    announcement = announcements.get_announcement(announcement_id)
    if not announcement:
        abort(404)

    amount_raw = request.form["amount"].strip()
    if not amount_raw.isdigit() or int(amount_raw) not in (1, 2):
        flash("VIRHE: Ilmoittautumismäärän on oltava 1 tai 2.")
        return redirect("/page/" + str(announcement_id))

    amount = int(amount_raw)
    existing_amount = announcements.get_user_checkin_amount(announcement_id, session["user_id"])
    if existing_amount + amount > 2:
        flash("VIRHE: Voit ilmoittaa tähän vuoroon yhteensä enintään 2 pelaajaa.")
        return redirect("/page/" + str(announcement_id))

    announcements.add_checkin(announcement_id, session["user_id"], amount)
    flash("Ilmoittautuminen on tallennettu!")
    return redirect("/page/" + str(announcement_id))


@app.route("/edit_announcement/<int:announcement_id>")
def edit_announcement(announcement_id):
    """Render the edit form for an existing announcement."""
    require_login()
    announcement = announcements.get_announcement(announcement_id)
    if not announcement:
        abort(404)
    if announcement["user_id"] != session["user_id"]:
        abort(403)

    all_classes = announcements.get_all_classes()
    current_classes = dict(announcements.get_classes(announcement_id))
    return render_template(
        "edit_announcement.html",
        announcement=announcement,
        classes=all_classes,
        current_classes=current_classes,
    )


@app.route("/update_announcement", methods=["POST"])
def update_announcement():
    """Validate and apply updates to an existing announcement."""
    require_login()
    check_csrf()

    announcement_id = request.form["announcement_id"]
    announcement = announcements.get_announcement(announcement_id)
    if not announcement:
        abort(404)
    if announcement["user_id"] != session["user_id"]:
        abort(403)

    title = request.form["title"].strip()
    description = request.form["description"].strip()
    min_players_raw = request.form["min_players"].strip()
    all_classes = announcements.get_all_classes()
    selected_classes = parse_classes(all_classes)

    error = None
    min_players = 0
    if not title or len(title) > 50:
        error = "VIRHE: Otsikon on oltava 1-50 merkkiä pitkä."
    elif not description or len(description) > 1000:
        error = "VIRHE: Kuvauksen on oltava 1-1000 merkkiä pitkä."
    elif not min_players_raw.isdigit() or not 8 <= int(min_players_raw) <= 20:
        error = "VIRHE: Pelaajien vähimmäismäärän on oltava kokonaisluku väliltä 8-20."
    else:
        min_players = int(min_players_raw)

    if error:
        flash(error)
        edited = {
            "id": announcement["id"],
            "title": title,
            "description": description,
            "min_players": min_players_raw,
        }
        return render_template(
            "edit_announcement.html",
            announcement=edited,
            classes=all_classes,
            current_classes=dict(selected_classes),
        )

    announcements.update_announcement(
        announcement_id, title, description, min_players, selected_classes
    )
    flash("Ilmoitusta on muokattu!")
    return redirect("/page/" + str(announcement_id))


@app.route("/remove_announcement/<int:announcement_id>", methods=["GET", "POST"])
def remove_announcement(announcement_id):
    """Confirm and delete an announcement owned by the logged-in user."""
    require_login()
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
        flash("Ilmoitus on poistettu!")
        return redirect("/")
    return redirect("/page/" + str(announcement_id))


@app.route("/find_announcement")
def find_announcement():
    """Search announcements using an optional query parameter."""
    query = request.args.get("query", "")
    results = announcements.find_announcements(query) if query else []
    return render_template("find_announcement.html", query=query, results=results)


@app.route("/images/<int:announcement_id>")
def edit_images(announcement_id):
    """Render the image management page for an announcement."""
    require_login()
    announcement = announcements.get_announcement(announcement_id)
    if not announcement:
        abort(404)
    if announcement["user_id"] != session["user_id"]:
        abort(403)
    images = announcements.get_images(announcement_id)
    return render_template("images.html", announcement=announcement, images=images)


@app.route("/add_image", methods=["POST"])
def add_image():
    """Upload a PNG image (max 100 KB) to an announcement."""
    require_login()
    check_csrf()

    announcement_id = request.form["announcement_id"]
    announcement = announcements.get_announcement(announcement_id)
    if not announcement:
        abort(404)
    if announcement["user_id"] != session["user_id"]:
        abort(403)

    file = request.files.get("image")
    if not file or not file.filename.endswith(".png"):
        flash("VIRHE: Kuvan on oltava PNG-muodossa (.png).")
        return redirect("/images/" + str(announcement_id))

    image = file.read()
    if len(image) > 100 * 1024:
        flash("VIRHE: Kuvan enimmäiskoko on 100 kt.")
        return redirect("/images/" + str(announcement_id))

    announcements.add_image(announcement_id, image)
    flash("Kuva on lisätty!")
    return redirect("/page/" + str(announcement_id))


@app.route("/image/<int:image_id>")
def show_image(image_id):
    """Serve a stored PNG image by ID."""
    image = announcements.get_image(image_id)
    if not image:
        abort(404)
    response = make_response(bytes(image))
    response.headers.set("Content-Type", "image/png")
    return response


@app.route("/remove_images", methods=["POST"])
def remove_images():
    """Delete selected images from an announcement."""
    require_login()
    check_csrf()

    announcement_id = request.form["announcement_id"]
    announcement = announcements.get_announcement(announcement_id)
    if not announcement:
        abort(404)
    if announcement["user_id"] != session["user_id"]:
        abort(403)

    for image_id in request.form.getlist("image_id"):
        announcements.remove_image(announcement_id, image_id)

    flash("Valitut kuvat on poistettu!")
    return redirect("/page/" + str(announcement_id))


@app.route("/user/<int:user_id>")
def show_user(user_id):
    """Render a user's profile page with their created announcements."""
    user = users.get_user(user_id)
    if not user:
        abort(404)
    user_announcements = users.get_announcements(user_id)
    return render_template("show_users.html", user=user, announcements=user_announcements)


@app.route("/register")
def register():
    """Render the account registration form."""
    return render_template("register.html", username="")


@app.route("/create", methods=["POST"])
def create():
    """Validate and create a new user account, preserving username on error."""
    username = request.form["username"].strip()
    password1 = request.form["password1"]
    password2 = request.form["password2"]

    if not username or len(username) > 30:
        flash("VIRHE: Käyttäjätunnuksen on oltava 1-30 merkkiä pitkä.")
        return render_template("register.html", username=username)
    if users.user_exists(username):
        flash("VIRHE: Käyttäjätunnus on jo varattu.")
        return render_template("register.html", username=username)
    if len(password1) < 4:
        flash("VIRHE: Salasanan on oltava vähintään 4 merkkiä pitkä.")
        return render_template("register.html", username=username)
    if password1 != password2:
        flash("VIRHE: Salasanat eivät täsmää.")
        return render_template("register.html", username=username)

    try:
        users.create_user(username, password1)
    except sqlite3.IntegrityError:
        flash("VIRHE: Käyttäjätunnus on jo varattu.")
        return render_template("register.html", username=username)

    flash("Tunnus on luotu! Voit nyt kirjautua sisään.")
    return redirect("/login")


@app.route("/login", methods=["GET", "POST"])
def login():
    """Handle user login and initialize session CSRF token."""
    if request.method == "GET":
        return render_template("login.html", username="")

    username = request.form["username"].strip()
    password = request.form["password"]
    user_id = users.check_login(username, password)
    if user_id:
        session["user_id"] = user_id
        session["username"] = username
        session["csrf_token"] = secrets.token_hex(16)
        return redirect("/")

    flash("VIRHE: Väärä tunnus tai salasana.")
    return render_template("login.html", username=username)


@app.route("/logout")
def logout():
    """Log out the current user by clearing session values."""
    session.pop("user_id", None)
    session.pop("username", None)
    session.pop("csrf_token", None)
    return redirect("/")
