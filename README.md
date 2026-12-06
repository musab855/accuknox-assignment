# AccuKnox Assignment

Solutions for the AccuKnox AI Security Engineer Trainee assignment, covering Python, SQLite, and data processing.

## Files

| File | Purpose |
|---|---|
| `task1_books.py` | Fetches books from the Open Library API and stores them in SQLite |
| `task2_scores.py` | Calculates the average of student scores and draws a bar chart |
| `task3_csv_import.py` | Imports users from `users.csv` into SQLite |
| `users.csv` | Input data for Task 3 |
| `SQL_duplicate_emails.py` | Most complex SQL query: finds duplicate emails using `GROUP BY` and `HAVING` |
| `[name of your complex Python file]` | [One-line description] |
| `.gitignore` | Excludes generated `.db` and `.png` files |

## Setup

Requires Python 3 and the `requests` and `matplotlib` packages:

```
pip install requests matplotlib
```
## Assignments

- Assignment 1 (code): see the Files table above.
- Assignment 2 (written answers): [docs/Musab_Salmani_Assignment2.pdf](docs/Musab_Salmani_Assignment2.pdf)
- Assignment 3 (project): [docs/Musab_Salmani_Assignment3.pdf](docs/Musab_Salmani_Assignment3.pdf)


## Task 1: Books API to SQLite

- **Data source:** Open Library Search API (`https://openlibrary.org/search.json`). No API key is needed.
- **Assumption:** The script fetches books matching the query "dune" with a limit of 3.
- **Storage:** One `books` table with `title`, `author`, and `year`. Multiple authors are joined into one string separated by commas.
- **Database file:** `[book.db or books.db, check your code]`
- **Duplicates:** `UNIQUE(title, author)` with `INSERT OR IGNORE`, so running the script again does not add duplicate rows.
- **Run:** `python task1_books.py`

## Task 2: Student Scores

- **Data source:** No public scores API was specified, so `get_students()` returns mock data. It simulates an API response.
- **Assumption:** `average_score` returns 0 for an empty list.
- **Output:** A bar chart with a dashed line at the average, saved to `scores.png`.
- **Run:** `python task2_scores.py`

## Task 3: CSV Import to SQLite

- **Input:** `users.csv` with the header `Name,Email`, read with `csv.DictReader`.
- **Storage:** A `users` table in `users.db`, separate from the Task 1 database.
- **Duplicates:** `email` is `UNIQUE`, and inserts use `INSERT OR IGNORE`. The first record for an email is kept.
- **Testing:** The script was run several times, and a duplicate-email row was added to `users.csv` to confirm the table count stayed the same.
- **Run:** `python task3_csv_import.py`

## SQL: Duplicate Emails (Most Complex SQL Query)

This is the most complex SQL query in this repository.

- Creates a sample `Users` table in an in-memory SQLite database.
- Uses `GROUP BY` with `HAVING COUNT(*) > 1` to find emails that appear more than once, sorted by count.
- **Run:** `python SQL_duplicate_emails.py`
- **Expected output:** `('asha@gmail.com', 2)`
