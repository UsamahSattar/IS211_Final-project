# IS211 Course Project – Option 1: Book Catalogue

**Author:** Usamah Sattar  
**Date:** 12-1-2025 
**Institution:** (IS-211)

---

## Abstract
This project implements a minimal book catalogue web application using the Flask microframework and SQLite. The application supports user login, adding books by ISBN via the Google Books API, listing persisted books with metadata (title, author, page count, average rating, and cover thumbnail), and deleting entries. The codebase follows a clean modular structure (blueprints, models, and templates) and satisfies the core deliverables for IS211 Project Option 1.

## Introduction
The objective is to design a simple CRUD-style web app demonstrating HTTP routing, persistent storage, and third‑party API integration. Flask was selected for its lightweight approach and clarity of request handling and templating. SQLite provides a file‑based database that is easy to initialize and ship with the project.

## System Design
**Architecture.** The app is organized into distinct modules:
- `app.py` creates and configures the Flask application, registers blueprints, and initializes the database with a seeded demo user.
- `models.py` defines SQLAlchemy ORM models for `User` and `Book`, including a unique constraint preventing duplicate ISBN per user.
- `books.py` is a blueprint that handles adding a book by ISBN (via Google Books API) and deleting a stored book.
- `auth.py` is a blueprint that handles login/logout (simple credential check per project rules).
- `templates/` contains Jinja2 templates for base layout, login, dashboard, and a reusable book row partial.

**Data model.**
- `User(id, username, password)` with a one‑to‑many relationship to `Book`.
- `Book(id, user_id, isbn, title, author, page_count, avg_rating, thumbnail)` with a uniqueness constraint on (`user_id`, `isbn`).

**User flow.**
1. User visits `/` and is redirected to `/login` if not authenticated.  
2. After login, the dashboard lists saved books.  
3. The user enters an ISBN; the server queries the Google Books API and stores the first match.  
4. Books can be deleted from the table.

## Implementation Highlights
- **ISBN Lookup.** `books.py` calls `https://www.googleapis.com/books/v1/volumes?q=isbn:<ISBN>`, extracts fields from `volumeInfo`, and saves them.
- **Persistence.** SQLAlchemy with SQLite (`app.db`). Tables are auto‑created at startup.
- **Templates.** Jinja2 provides a simple dashboard and message flashes for user feedback.
- **Validation.** Basic checks ensure an ISBN is present, handle no‑result cases, and avoid duplicates for a user.

## How to Run
1. Create and activate a virtual environment.  
2. `pip install -r requirements.txt`  
3. `cp .env.example .env` (set `SECRET_KEY` if desired)  
4. `python app.py` and open `http://127.0.0.1:5000`  
5. Login using `demo` / `demo`. Enter an ISBN (e.g., `9781449372620`).

## Testing and Verification
- Manual test confirms login, add‑by‑ISBN, list, and delete work as intended.
- Screenshots (optional) can be included in an appendix to demonstrate each step.

## Security and Limitations
- Passwords are stored in plaintext per assignment constraints; do **not** use in production.
- The Google Books API is queried without an API key; rate‑limiting may apply.
- Input validation is minimal by design; form and server‑side validation can be extended.

## Conclusion
The application meets the project’s functional requirements while remaining concise and readable. The modular structure allows straightforward extension (e.g., user registration, Dockerization, and automated tests), which are proposed in the next steps of this enhancement plan.

## References
- Flask Project. (n.d.). *Flask documentation*. https://flask.palletsprojects.com/
- Google Developers. (n.d.). *Books API*. https://developers.google.com/books/docs/v1/using
- SQLAlchemy. (n.d.). *SQLAlchemy 2.0 documentation*. https://docs.sqlalchemy.org/
