import sqlite3

conn = sqlite3.connect("history.db")

cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS history(
id INTEGER PRIMARY KEY AUTOINCREMENT,
score INTEGER,
accuracy INTEGER
)
""")

conn.commit()


def save_history(score, accuracy):

    cursor.execute(
        "INSERT INTO history(score, accuracy) VALUES (?, ?)",
        (score, accuracy)
    )

    conn.commit()