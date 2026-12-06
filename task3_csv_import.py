import sqlite3

conn = sqlite3.connect("users.db")
cursor = conn.cursor()

cursor.execute(
    """CREATE TABLE IF NOT EXISTS users(
        email TEXT UNIQUE,
        name TEXT
    )
""")

import csv

with open("users.csv", newline="")as f:
    reader = csv.DictReader(f)
    for row in reader:
        cursor.execute(
            "INSERT OR IGNORE INTO users (name, email) VALUES(?,?)",
             (row["Name"], row["Email"])   
        )
conn.commit()
for row in cursor.execute("SELECT * FROM users;"):
    print(row)
conn.close()

import sqlite3

conn = sqlite3.connect("users.db")
print(conn.execute("SELECT COUNT(*) FROM users").fetchone())
print(conn.execute("SELECT * FROM users WHERE email = 'asha@gmail.com'").fetchall())
conn.close()
