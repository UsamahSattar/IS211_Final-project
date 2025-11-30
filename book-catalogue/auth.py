from flask import Blueprint, render_template, redirect, request, url_for, flash, session
from sqlalchemy import select
from db import SessionLocal
from models import User

bp = Blueprint("auth", __name__)

@bp.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form.get("username","").strip()
        password = request.form.get("password","")
        with SessionLocal() as db:
            user = db.execute(select(User).where(User.username == username)).scalar_one_or_none()
            if user and user.password == password:
                session["user_id"] = user.id
                return redirect(url_for("dashboard"))
        flash("Invalid credentials", "danger")
    return render_template("login.html")

@bp.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("auth.login"))


@bp.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        username = request.form.get("username","").strip()
        password = request.form.get("password","")
        if not username or not password:
            flash("Username and password are required.", "warning")
            return render_template("register.html", username=username)

        with SessionLocal() as db:
            # ensure unique username
            from sqlalchemy import select
            from models import User
            exists = db.execute(select(User).where(User.username==username)).scalar_one_or_none()
            if exists:
                flash("That username is already taken.", "warning")
                return render_template("register.html", username=username)
            user = User(username=username, password=password)
            db.add(user)
            db.commit()
            flash("Account created. Please log in.", "success")
            return redirect(url_for("auth.login"))
    return render_template("register.html")
