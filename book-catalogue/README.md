# Book Catalogue (IS211 Project Option 1)

A minimal Flask app that lets a user log in, add books by ISBN via the Google Books API, list them, and delete them.  
Meets the assignment’s base requirements (Flask, DB model, ISBN search/store title/author/page count/average rating, list + delete, simple login). Extra credit ready: add users table already present; thumbnails saved/displayed.

## Quick start

```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env  # optional, and edit SECRET_KEY
python app.py
```

Open http://127.0.0.1:5000 and log in with `demo` / `demo`.

## Notes
- DB: SQLite (`app.db`), SQLAlchemy models in `models.py`.
- ISBN lookup: `https://www.googleapis.com/books/v1/volumes?q=isbn:<ISBN>`.
- To extend: handle multiple matches, search by title, add categories, etc.
