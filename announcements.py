"""Database operations for ice hockey club announcements, checkins, and images."""

import db


def get_all_classes():
    """Return all available classification categories and their values."""
    sql = "SELECT title, value FROM classes ORDER BY id"
    result = db.query(sql)

    classes = {}
    for title, value in result:
        classes[title] = []
    for title, value in result:
        classes[title].append(value)

    return classes


def add_announcement(title, description, min_players, user_id, classes):
    """Insert a new announcement and its classifications into the database."""
    sql = """INSERT INTO announcements (title, description, min_players, user_id)
             VALUES (?, ?, ?, ?)"""
    db.execute(sql, [title, description, min_players, user_id])

    announcement_id = db.last_insert_id()

    sql = """INSERT INTO announcement_classes (announcement_id, title, value)
             VALUES (?, ?, ?)"""
    for class_title, class_value in classes:
        db.execute(sql, [announcement_id, class_title, class_value])


def add_checkin(announcement_id, user_id, amount):
    """Add a player checkin to an announcement."""
    sql = """INSERT INTO check_ins (announcement_id, user_id, amount)
             VALUES (?, ?, ?)"""
    db.execute(sql, [announcement_id, user_id, amount])


def get_checkins(announcement_id):
    """Return all checkins for a specific announcement."""
    sql = """SELECT check_ins.amount, users.id, users.username
             FROM check_ins, users
             WHERE check_ins.announcement_id = ? AND check_ins.user_id = users.id
             ORDER BY check_ins.id DESC"""
    return db.query(sql, [announcement_id])

def get_user_checkin_amount(announcement_id, user_id):
    """Return total number of players a user has already checked in for an announcement."""
    sql = """SELECT COALESCE(SUM(amount), 0)
             FROM check_ins
             WHERE announcement_id = ? AND user_id = ?"""
    result = db.query(sql, [announcement_id, user_id])
    return result[0][0] if result else 0


def get_classes(announcement_id):
    """Return all classifications attached to a specific announcement."""
    sql = "SELECT title, value FROM announcement_classes WHERE announcement_id = ?"
    return db.query(sql, [announcement_id])


def announcement_count():
    """Return the total number of announcements."""
    sql = "SELECT COUNT(*) FROM announcements"
    return db.query(sql)[0][0]


def get_announcements(page=1, page_size=10):
    """Fetch a paginated list of announcements with creator info and checkin counts."""
    sql = """SELECT announcements.id,
                    announcements.title,
                    users.id AS user_id,
                    users.username,
                    (SELECT COUNT(*)
                     FROM check_ins
                     WHERE announcement_id = announcements.id) AS checkin_count
             FROM announcements
             JOIN users ON announcements.user_id = users.id
             ORDER BY announcements.id DESC
             LIMIT ? OFFSET ?"""
    limit = page_size
    offset = page_size * (page - 1)
    return db.query(sql, [limit, offset])

def get_announcement(announcement_id):
    """Return full details for a single announcement or None if not found."""
    sql = """SELECT announcements.id,
                    announcements.title,
                    announcements.description,
                    announcements.min_players,
                    users.id AS user_id,
                    users.username
             FROM announcements, users
             WHERE announcements.user_id = users.id AND
                   announcements.id = ?"""
    result = db.query(sql, [announcement_id])
    return result[0] if result else None


def update_announcement(announcement_id, title, description, min_players, classes):
    """Update an existing announcement and replace its classifications."""
    sql = """UPDATE announcements SET title = ?,
                                      description = ?,
                                      min_players = ?
                                  WHERE id = ?"""
    db.execute(sql, [title, description, min_players, announcement_id])

    sql = "DELETE FROM announcement_classes WHERE announcement_id = ?"
    db.execute(sql, [announcement_id])

    sql = """INSERT INTO announcement_classes (announcement_id, title, value)
             VALUES (?, ?, ?)"""
    for class_title, class_value in classes:
        db.execute(sql, [announcement_id, class_title, class_value])


def remove_announcement(announcement_id):
    """Delete an announcement and all its related checkins, classes, and images."""
    db.execute("DELETE FROM check_ins WHERE announcement_id = ?", [announcement_id])
    db.execute("DELETE FROM announcement_classes WHERE announcement_id = ?", [announcement_id])
    db.execute("DELETE FROM images WHERE announcement_id = ?", [announcement_id])
    db.execute("DELETE FROM announcements WHERE id = ?", [announcement_id])


def find_announcements(query):
    """Search announcements by keyword in title or description."""
    sql = """SELECT id, title
             FROM announcements
             WHERE title LIKE ? OR description LIKE ?
             ORDER BY id DESC"""
    like = "%" + query + "%"
    return db.query(sql, [like, like])


def get_images(announcement_id):
    """Return image IDs for an announcement."""
    sql = "SELECT id FROM images WHERE announcement_id = ?"
    return db.query(sql, [announcement_id])


def add_image(announcement_id, image):
    """Store a PNG image blob for an announcement."""
    sql = "INSERT INTO images (announcement_id, image) VALUES (?, ?)"
    db.execute(sql, [announcement_id, image])


def get_image(image_id):
    """Retrieve a single image blob by its ID."""
    sql = "SELECT image FROM images WHERE id = ?"
    result = db.query(sql, [image_id])
    return result[0][0] if result else None


def remove_image(announcement_id, image_id):
    """Delete a specific image belonging to an announcement."""
    sql = "DELETE FROM images WHERE id = ? AND announcement_id = ?"
    db.execute(sql, [image_id, announcement_id])
