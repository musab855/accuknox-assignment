# Assignment Submission

## Task 1: Books API to SQLite
- Data source: Open Library Search API (https://openlibrary.org/search.json), no API key needed.
- Stored in one `books` table with title, author, and year.
- Multiple authors are joined into one string separated by commas.
- Duplicates are prevented with `UNIQUE(title, author)` and `INSERT OR IGNORE`.

## Task 2: Student Scores
- No public scores API was specified, so `get_students()` returns mock data.
- `average_score` returns 0 for an empty list.
- The bar chart is saved to `scores.png`.

## Task 3: CSV Import to SQLite
- Reads user records (name, email) from `users.csv` using `csv.DictReader`. The header row must be `Name,Email`.
- Inserts rows into a `users` table in `users.db`, separate from `books.db` used in Task 1.
- `email` is set to `UNIQUE`, and the insert uses `INSERT OR IGNORE`, so re-running the script or including a repeated email does not create duplicate rows. The first record for an email is kept.
- Tested by running the script three times and adding a duplicate email row: the table count stayed at 5, and the original name was kept.
- Run with: `python task3.py`