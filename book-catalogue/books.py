import requests
from flask import Blueprint, request, redirect, url_for, flash, session
from sqlalchemy import select
from db import SessionLocal
from models import Book, User

bp = Blueprint("books", __name__)

def current_user(db):
    uid = session.get("user_id")
    return db.get(User, uid) if uid else None

@bp.post("/books/add_isbn")
def add_isbn():
    isbn = request.form.get("isbn","").strip().replace("-", "")
    if not isbn:
        flash("Please enter an ISBN.", "warning")
        return redirect(url_for("dashboard"))

    url = f"https://www.googleapis.com/books/v1/volumes?q=isbn:{isbn}"
    try:
        r = requests.get(url, timeout=8)
        r.raise_for_status()
        data = r.json()
        items = data.get("items", [])
        if not items:
            flash("No results from Google Books for that ISBN.", "warning")
            return redirect(url_for("dashboard"))
        info = items[0].get("volumeInfo", {})
        title = info.get("title") or "Unknown title"
        authors = ", ".join(info.get("authors", []))
        page_count = info.get("pageCount")
        avg_rating = info.get("averageRating")
        thumb = (info.get("imageLinks") or {}).get("thumbnail")

        with SessionLocal() as db:
            user = current_user(db)
            if not user:
                flash("Please log in.", "warning")
                return redirect(url_for("auth.login"))
            existing = db.execute(
                select(Book).where(Book.user_id==user.id, Book.isbn==isbn)
            ).scalar_one_or_none()
            if existing:
                flash("That ISBN is already in your list.", "info")
                return redirect(url_for("dashboard"))

            db.add(Book(isbn=isbn, title=title, author=authors,
                        page_count=page_count, avg_rating=avg_rating,
                        thumbnail=thumb, owner=user))
            db.commit()
        flash("Book added.", "success")
    except requests.RequestException:
        flash("Error calling Google Books API.", "danger")
    except ValueError:
        flash("Error processing JSON response.", "danger")
    return redirect(url_for("dashboard"))

@bp.post("/books/<int:book_id>/delete")
def delete_book(book_id):
    with SessionLocal() as db:
        user = current_user(db)
        if not user:
            flash("Please log in.", "warning")
            return redirect(url_for("auth.login"))
        book = db.get(Book, book_id)
        if not book or book.user_id != user.id:
            flash("Not found.", "warning")
            return redirect(url_for("dashboard"))
        db.delete(book)
        db.commit()
        flash("Book deleted.", "success")
    return redirect(url_for("dashboard"))
