
from flask import Flask, render_template, redirect, url_for, flash
from flask_wtf.csrf import CSRFProtect
from flask_login import (
    LoginManager, login_user, logout_user,
    login_required, current_user
)
from werkzeug.security import generate_password_hash, check_password_hash

from models import db, User, Palette, Analysis
from forms import RegistrationForm, LoginForm
from config import Config

app = Flask(__name__)
app.config.from_object(Config)

csrf = CSRFProtect(app)
db.init_app(app)

login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = "login"


@login_manager.user_loader
def load_user(user_id):
    return db.session.get(User, int(user_id))


@app.route("/")
def home():
    return redirect(url_for("login"))


# REGISTRATION
@app.route("/register", methods=["GET", "POST"])
def register():

    form = RegistrationForm()

    if form.validate_on_submit():

        existing_user = User.query.filter(
            (User.username == form.username.data) |
            (User.email == form.email.data)
        ).first()

        if existing_user:
            flash("Username or email already exists.")
            return render_template("register.html", form=form)

        hashed_password = generate_password_hash(
            form.password.data
        )

        new_user = User(
            username=form.username.data,
            email=form.email.data,
            password_hash=hashed_password
        )

        db.session.add(new_user)
        db.session.commit()

        flash("Account successfully created!")

        return redirect(url_for("login"))

    return render_template("register.html", form=form)


# SIGN IN
@app.route("/login", methods=["GET", "POST"])
def login():

    form = LoginForm()

    if form.validate_on_submit():

        user = User.query.filter_by(
            username=form.username.data
        ).first()

        if user and check_password_hash(
            user.password_hash,
            form.password.data
        ):

            login_user(user)

            return redirect(url_for("dashboard"))

        flash("Incorrect username or password.")

    return render_template("signin.html", form=form)


# DASHBOARD
@app.route("/dashboard")
@login_required
def dashboard():

    palettes = Palette.query.filter_by(
        user_id=current_user.user_id
    ).all()

    analyses = Analysis.query.filter_by(
        user_id=current_user.user_id
    ).all()

    return render_template(
        "dashboard.html",
        username=current_user.username,
        palettes=palettes,
        analyses=analyses
    )


# LOGOUT
@app.route("/logout", methods=["POST"])
@login_required
def logout():

    logout_user()

    flash("You have successfully signed out.")

    return redirect(url_for("login"))


if __name__ == "__main__":

    app.run(debug=True)
