"""Database operations for announcements, classes, check-ins, and images."""

import db


def get_all_classes():
    """Return all available classification categories and their options."""
    sql = "SELECT title, value FROM classes ORDER BY id"
    result = db.query(sql)

    classes = {}
    for title, _ in result:
        classes[title] = []
    for title, value in result:
        classes[title].append(value)

    return classes


def add_announcement(title, description, vahimmaismaara, user_id, classes):
    """Insert a new announcement with its classes and return its ID."""
    sql = """INSERT INTO announcements (title, description, vähimmäismäärä, user_id)
             VALUES (?, ?, ?, ?)"""
    db.execute(sql, [title, description, vahimmaismaara, user_id])

    announcement_id = db.last_insert_id()

    sql = "INSERT INTO announcement_classes (announcement_id, title, value) VALUES (?, ?, ?)"
    for class_title, class_value in classes:
        db.execute(sql, [announcement_id, class_title, class_value])

    return announcement_id


def add_checkin(announcement_id, user_id, amount):
    """Record a user's check-in for an announcement."""
    sql = "INSERT INTO check_ins (announcement_id, user_id, amount) VALUES (?, ?, ?)"
    db.execute(sql, [announcement_id, user_id, amount])


def get_checkins(announcement_id):
    """Return all check-ins for a specific announcement."""
    sql = """SELECT check_ins.amount, users.id, users.username
             FROM check_ins, users
             WHERE check_ins.announcement_id = ? AND check_ins.user_id = users.id
             ORDER BY check_ins.id DESC"""
    return db.query(sql, [announcement_id])


def get_images(announcement_id):
    """Return image IDs associated with an announcement."""
    sql = "SELECT id FROM images WHERE announcement_id = ?"
    return db.query(sql, [announcement_id])


def add_image(announcement_id, image):
    """Save a binary PNG image for an announcement."""
    sql = "INSERT INTO images (announcement_id, image) VALUES (?, ?)"
    db.execute(sql, [announcement_id, image])


def get_image(image_id):
    """Return binary image data by image ID, or None if not found."""
    sql = "SELECT image FROM images WHERE id = ?"
    result = db.query(sql, [image_id])
    return result[0][0] if result else None


def remove_image(announcement_id, image_id):
    """Delete an image belonging to a specific announcement."""
    sql = "DELETE FROM images WHERE id = ? AND announcement_id = ?"
    db.execute(sql, [image_id, announcement_id])


def has_checked_in(announcement_id, user_id):
    """Return True if the user has already checked in to the announcement."""
    sql = "SELECT id FROM check_ins WHERE announcement_id = ? AND user_id = ?"
    result = db.query(sql, [announcement_id, user_id])
    return bool(result)


def get_classes(announcement_id):
    """Return selected classification titles and values for an announcement."""
    sql = "SELECT title, value FROM announcement_classes WHERE announcement_id = ?"
    return db.query(sql, [announcement_id])


def get_announcements():
    """Return all announcements with creator details and check-in counts."""
    sql = """SELECT announcements.id, announcements.title, users.id user_id, users.username,
                    COUNT(check_ins.id) checkin_count
             FROM announcements JOIN users ON announcements.user_id = users.id
                                LEFT JOIN check_ins ON announcements.id = check_ins.announcement_id
             GROUP BY announcements.id
             ORDER BY announcements.id DESC"""
    return db.query(sql)


def get_user_announcements(user_id):
    """Return all announcements created by a specific user."""
    sql = "SELECT id, title FROM announcements WHERE user_id = ? ORDER BY id DESC"
    return db.query(sql, [user_id])


def get_announcement(announcement_id):
    """Return full details of a single announcement, or None if not found."""
    sql = """SELECT announcements.id, announcements.title, announcements.description,
                    announcements.vähimmäismäärä, announcements.user_id, users.username
             FROM announcements, users
             WHERE announcements.user_id = users.id AND announcements.id = ?"""
    result = db.query(sql, [announcement_id])
    return result[0] if result else None


def update_announcement(announcement_id, title, description, vahimmaismaara, classes):
    """Update an existing announcement and replace its classification tags."""
    sql = """UPDATE announcements SET title = ?, description = ?, vähimmäismäärä = ?
             WHERE id = ?"""
    db.execute(sql, [title, description, vahimmaismaara, announcement_id])

    sql = "DELETE FROM announcement_classes WHERE announcement_id = ?"
    db.execute(sql, [announcement_id])

    sql = "INSERT INTO announcement_classes (announcement_id, title, value) VALUES (?, ?, ?)"
    for class_title, class_value in classes:
        db.execute(sql, [announcement_id, class_title, class_value])


def remove_announcement(announcement_id):
    """Delete an announcement and all its related records."""
    sql = "DELETE FROM check_ins WHERE announcement_id = ?"
    db.execute(sql, [announcement_id])
    sql = "DELETE FROM images WHERE announcement_id = ?"
    db.execute(sql, [announcement_id])
    sql = "DELETE FROM announcement_classes WHERE announcement_id = ?"
    db.execute(sql, [announcement_id])
    sql = "DELETE FROM announcements WHERE id = ?"
    db.execute(sql, [announcement_id])


def find_announcements(query):
    """Search announcements by matching query against title or description."""
    sql = """SELECT id, title
             FROM announcements
             WHERE title LIKE ? OR description LIKE ?
             ORDER BY id DESC"""
    like = "%" + query + "%"
    return db.query(sql, [like, like])
