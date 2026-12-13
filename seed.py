"""Populate the database with large test data for performance testing."""

import random
import sqlite3

db = sqlite3.connect("database.db")

db.execute("DELETE FROM check_ins")
db.execute("DELETE FROM announcement_classes")
db.execute("DELETE FROM images")
db.execute("DELETE FROM announcements")
db.execute("DELETE FROM users")

USER_COUNT = 1000
ANNOUNCEMENT_COUNT = 10**5
CHECK_IN_COUNT = 10**6

for i in range(1, USER_COUNT + 1):
    db.execute("INSERT INTO users (username) VALUES (?)",
               ["user" + str(i)])

for i in range(1, ANNOUNCEMENT_COUNT + 1):
    user_id = random.randint(1, USER_COUNT)
    min_players = random.randint(8, 20)
    db.execute("""INSERT INTO announcements (title, description, min_players, user_id)
                  VALUES (?, ?, ?, ?)""",
               ["announcement" + str(i), "description" + str(i), min_players, user_id])

for i in range(1, CHECK_IN_COUNT + 1):
    user_id = random.randint(1, USER_COUNT)
    announcement_id = random.randint(1, ANNOUNCEMENT_COUNT)
    amount = random.randint(1, 2)
    db.execute("""INSERT INTO check_ins (announcement_id, user_id, amount)
                  VALUES (?, ?, ?)""",
               [announcement_id, user_id, amount])

db.commit()
db.close()
