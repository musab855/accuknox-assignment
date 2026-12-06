import sqlite3

conn = sqlite3.connect(":memory:")  # temporary database, nothing saved to disk
cursor = conn.cursor()

cursor.executescript("""
CREATE TABLE IF NOT EXISTS Users (
    id INTEGER PRIMARY KEY,
    email TEXT,
    name TEXT
);

INSERT INTO Users (email, name) VALUES
    ('asha@gmail.com', 'Asha'),
    ('asha@gmail.com', 'Asha K'),
    ('ravi@gmail.com', 'Ravi');
""")

cursor.execute("""
SELECT email, COUNT(*) AS num_accounts
FROM Users
GROUP BY email
HAVING COUNT(*) > 1
ORDER BY num_accounts DESC, email;
""")

for row in cursor.fetchall():
    print(row)

conn.close()
