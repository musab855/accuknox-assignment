import requests

url = "https://openlibrary.org/search.json"
params = {"q": "dune", "limit": 3}

response = requests.get(url, params=params, timeout=10)
response.raise_for_status()   # raises an error if the request failed

data = response.json()
for doc in data["docs"]:
    print(doc.get("title"), "|", doc.get("author_name"), "|", doc.get("first_publish_year"))


import sqlite3

connection = sqlite3.connect("book.db")
cursor = connection.cursor()

cursor.execute("""
    CREATE TABLE IF NOT EXISTS books(
    id INTEGER PRIMARY KEY,
    title TEXT,
    author TEXT,
    year INTEGER)
""")
for doc in data["docs"]:
    authors = ", ".join(doc.get("author_name", []))

    cursor.execute(
        "INSERT INTO books (title, author, year) values (?,?,?)",
            (doc["title"], authors, doc.get("first_publish_year"))

    )

connection.commit()
connection.close()

import sqlite3
conn = sqlite3.connect("book.db")
for row in conn.execute("SELECT * FROM books"):
    print(row)
conn.close()
