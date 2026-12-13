import db


def get_all_classes():
    sql = "SELECT title, value FROM classes ORDER BY id"
    result = db.query(sql)

    classes = {}
    for title, value in result:
        classes[title] = []
    for title, value in result:
        classes[title].append(value)

    return classes


def add_announcement(title, description, vähimmäismäärä, user_id, classes):
    sql = "INSERT INTO announcements (title, description, vähimmäismäärä, user_id) VALUES (?, ?, ?, ?)"
    db.execute(sql, [title, description, vähimmäismäärä, user_id])

    announcement_id = db.last_insert_id()

    sql = "INSERT INTO announcement_classes (announcement_id, title, value) VALUES (?, ?, ?)"
    for title, value in classes:
        db.execute(sql, [announcement_id, title, value])

    return announcement_id


def add_checkin(announcement_id, user_id, amount):
    sql = "INSERT INTO check_ins (announcement_id, user_id, amount) VALUES (?, ?, ?)"
    db.execute(sql, [announcement_id, user_id, amount])


def get_checkins(announcement_id):
    sql = """SELECT check_ins.amount, users.id, users.username
             FROM check_ins, users
             WHERE check_ins.announcement_id = ? AND check_ins.user_id = users.id
             ORDER BY check_ins.id DESC"""
    return db.query(sql, [announcement_id])


def get_images(announcement_id):
    sql = "SELECT id FROM images WHERE announcement_id = ?"
    return db.query(sql, [announcement_id])


def add_image(announcement_id, image):
    sql = "INSERT INTO images (announcement_id, image) VALUES (?, ?)"
    db.execute(sql, [announcement_id, image])


def get_image(image_id):
    sql = "SELECT image FROM images WHERE id = ?"
    result = db.query(sql, [image_id])
    return result[0][0] if result else None


def remove_image(announcement_id, image_id):
    sql = "DELETE FROM images WHERE id = ? AND announcement_id = ?"
    db.execute(sql, [image_id, announcement_id])


def has_checked_in(announcement_id, user_id):
    sql = "SELECT id FROM check_ins WHERE announcement_id = ? AND user_id = ?"
    result = db.query(sql, [announcement_id, user_id])
    return bool(result)


def get_classes(announcement_id):
    sql = "SELECT title, value FROM announcement_classes WHERE announcement_id = ?"
    return db.query(sql, [announcement_id])


def get_announcements():
    sql = """SELECT announcements.id, announcements.title, users.id user_id, users.username,
                    COUNT(check_ins.id) checkin_count
             FROM announcements JOIN users ON announcements.user_id = users.id
                                LEFT JOIN check_ins ON announcements.id = check_ins.announcement_id
             GROUP BY announcements.id
             ORDER BY announcements.id DESC"""
    return db.query(sql)


def get_user_announcements(user_id):
    sql = "SELECT id, title FROM announcements WHERE user_id = ? ORDER BY id DESC"
    return db.query(sql, [user_id])


def get_announcement(announcement_id):
    sql = """SELECT announcements.id, announcements.title, announcements.description, announcements.vähimmäismäärä, announcements.user_id, users.username
             FROM announcements, users
             WHERE announcements.user_id = users.id AND announcements.id = ?"""
    result = db.query(sql, [announcement_id])
    return result[0] if result else None


def update_announcement(announcement_id, title, description, vähimmäismäärä, classes):
    sql = """UPDATE announcements SET title = ?, description = ?, vähimmäismäärä = ?
             WHERE id = ?"""
    db.execute(sql, [title, description, vähimmäismäärä, announcement_id])

    sql = "DELETE FROM announcement_classes WHERE announcement_id = ?"
    db.execute(sql, [announcement_id])

    sql = "INSERT INTO announcement_classes (announcement_id, title, value) VALUES (?, ?, ?)"
    for title, value in classes:
        db.execute(sql, [announcement_id, title, value])


def remove_announcement(announcement_id):
    sql = "DELETE FROM check_ins WHERE announcement_id = ?"
    db.execute(sql, [announcement_id])
    sql = "DELETE FROM images WHERE announcement_id = ?"
    db.execute(sql, [announcement_id])
    sql = "DELETE FROM announcement_classes WHERE announcement_id = ?"
    db.execute(sql, [announcement_id])
    sql = "DELETE FROM announcements WHERE id = ?"
    db.execute(sql, [announcement_id])


def find_announcements(query):
    sql = """SELECT id, title
             FROM announcements
             WHERE title LIKE ? OR description LIKE ?
             ORDER BY id DESC"""
    like = "%" + query + "%"
    return db.query(sql, [like, like])

