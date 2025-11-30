import os
from flask import Flask, render_template, redirect, url_for, session
from dotenv import load_dotenv
from db import SessionLocal
from models import init_db, User
from sqlalchemy import select

from auth import bp as auth_bp
from books import bp as books_bp

def create_app():
    load_dotenv()
    app = Flask(__name__)
    app.secret_key = os.getenv("SECRET_KEY", "dev-key")  # replace in .env in production

    # Initialize DB and seed user at startup (Flask 3 removed before_first_request)
    init_db()
    with SessionLocal() as db:
        exists = db.execute(select(User)).first()
        if not exists:
            db.add(User(username="demo", password="demo"))
            db.commit()

    app.register_blueprint(auth_bp)
    app.register_blueprint(books_bp)

    @app.route("/")
    def index():
        return redirect(url_for("dashboard"))

    @app.route("/dashboard")
    def dashboard():
        uid = session.get("user_id")
        if not uid:
            return redirect(url_for("auth.login"))
        from models import Book  # local import to avoid circulars
        with SessionLocal() as db:
            user = db.get(User, uid)
            books = user.books if user else []
        return render_template("dashboard.html", user=user, books=books)

    return app

if __name__ == "__main__":
    create_app().run(debug=True)
