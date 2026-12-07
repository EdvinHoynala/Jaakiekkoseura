CREATE TABLE users (
    id INTEGER PRIMARY KEY,
    username TEXT UNIQUE,
    password_hash TEXT
);

CREATE TABLE announcements (
    id INTEGER PRIMARY KEY,
    title TEXT,
    description TEXT,
    vähimmäismäärä INTEGER,
    user_id INTEGER REFERENCES users
);

CREATE TABLE check_ins (
    id INTEGER PRIMARY KEY,
    announcement_id INTEGER REFERENCES announcements,
    user_id INTEGER REFERENCES users,
    amount INTEGER
);

CREATE TABLE classes (
    id INTEGER PRIMARY KEY,
    title TEXT,
    value TEXT

);

CREATE TABLE announcement_classes (
    id INTEGER PRIMARY KEY,
    announcement_id INTEGER REFERENCES announcements,
    title TEXT,
    value TEXT

);

CREATE TABLE images (
    id INTEGER PRIMARY KEY,
    announcement_id INTEGER REFERENCES announcements,
    image BLOB
);