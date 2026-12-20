
from flask import Blueprint, render_template, request, redirect, url_for, flash
from werkzeug.security import generate_password_hash, check_password_hash
from flask_login import (
    UserMixin,
    login_user,
    logout_user,
    login_required,
    current_user
)
from database import db, login_manager
from urllib.parse import urlparse

auth = Blueprint("auth", __name__)

USER_CATEGORIES = [
    "student",
    "farmer",
    "pensioner",
    "small_business_owner",
    "citizen"
]


class User(UserMixin, db.Model):

    id = db.Column(db.Integer, primary_key=True)

    # Basic account details
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password = db.Column(db.String(255), nullable=False)

    role = db.Column(
        db.String(30),
        nullable=False,
        default="citizen"
    )

    # Personal details
    date_of_birth = db.Column(db.String(10))
    gender = db.Column(db.String(30))
    phone = db.Column(db.String(15))

    # Address details
    address = db.Column(db.String(300))
    village_city = db.Column(db.String(100))
    taluk = db.Column(db.String(100))
    district = db.Column(db.String(100))
    state = db.Column(db.String(100))
    pincode = db.Column(db.String(10))

    # Education details
    college_name = db.Column(db.String(200))
    university = db.Column(db.String(200))
    course = db.Column(db.String(150))
    current_year = db.Column(db.String(50))
    previous_percentage = db.Column(db.Float)
    cgpa = db.Column(db.Float)

    # Scholarship eligibility details
    annual_family_income = db.Column(db.Float)
    social_category = db.Column(db.String(50))

    @property
    def profile_complete(self):
        required_fields = [
            self.date_of_birth,
            self.gender,
            self.phone,
            self.address,
            self.village_city,
            self.district,
            self.state,
            self.pincode,
            self.college_name,
            self.course,
            self.current_year,
            self.annual_family_income
        ]

        return all(value not in (None, "") for value in required_fields)


@login_manager.user_loader
def load_user(user_id):
    try:
        return db.session.get(User, int(user_id))
    except (ValueError, TypeError):
        return None


# REGISTRATION
@auth.route("/register", methods=["GET", "POST"])
def register():

    if current_user.is_authenticated:
        return redirect(url_for("dashboard"))

    if request.method == "POST":

        name = request.form.get("name", "").strip()
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")
        role = request.form.get("role", "citizen").strip()

        if not name or not email or not password:
            flash("Please fill all required fields.", "error")
            return redirect(url_for("auth.register"))

        if len(name) > 100 or len(email) > 120:
            flash("Name or email is too long.", "error")
            return redirect(url_for("auth.register"))

        if len(password) < 6:
            flash("Password must contain at least 6 characters.", "error")
            return redirect(url_for("auth.register"))

        if role not in USER_CATEGORIES:
            flash("Please select a valid category.", "error")
            return redirect(url_for("auth.register"))

        existing_user = User.query.filter_by(email=email).first()

        if existing_user:
            flash("Email already registered.", "error")
            return redirect(url_for("auth.register"))

        new_user = User(
            name=name,
            email=email,
            password=generate_password_hash(password),
            role=role
        )

        try:
            db.session.add(new_user)
            db.session.commit()

            flash(
                "Registration successful! Please login and complete your profile.",
                "success"
            )
            return redirect(url_for("auth.login"))

        except Exception:
            db.session.rollback()
            flash("Registration failed. Please try again.", "error")
            return redirect(url_for("auth.register"))

    return render_template("register.html")


# STUDENT / USER PROFILE
@auth.route("/profile", methods=["GET", "POST"])
@login_required
def profile():

    if request.method == "POST":

        try:
            current_user.date_of_birth = request.form.get(
                "date_of_birth", ""
            ).strip()

            current_user.gender = request.form.get(
                "gender", ""
            ).strip()

            current_user.phone = request.form.get(
                "phone", ""
            ).strip()

            current_user.address = request.form.get(
                "address", ""
            ).strip()

            current_user.village_city = request.form.get(
                "village_city", ""
            ).strip()

            current_user.taluk = request.form.get(
                "taluk", ""
            ).strip()

            current_user.district = request.form.get(
                "district", ""
            ).strip()

            current_user.state = request.form.get(
                "state", ""
            ).strip()

            current_user.pincode = request.form.get(
                "pincode", ""
            ).strip()

            current_user.college_name = request.form.get(
                "college_name", ""
            ).strip()

            current_user.university = request.form.get(
                "university", ""
            ).strip()

            current_user.course = request.form.get(
                "course", ""
            ).strip()

            current_user.current_year = request.form.get(
                "current_year", ""
            ).strip()

            current_user.social_category = request.form.get(
                "social_category", ""
            ).strip()

            percentage = request.form.get(
                "previous_percentage", ""
            ).strip()

            cgpa_value = request.form.get(
                "cgpa", ""
            ).strip()

            income = request.form.get(
                "annual_family_income", ""
            ).strip()

            if current_user.phone and not current_user.phone.isdigit():
                raise ValueError("Enter a valid phone number.")

            if current_user.pincode and not current_user.pincode.isdigit():
                raise ValueError("Enter a valid PIN code.")

            if percentage:
                current_user.previous_percentage = float(percentage)
                if not 0 <= current_user.previous_percentage <= 100:
                    raise ValueError("Percentage must be between 0 and 100.")
            else:
                current_user.previous_percentage = None

            if cgpa_value:
                current_user.cgpa = float(cgpa_value)
                if not 0 <= current_user.cgpa <= 10:
                    raise ValueError("CGPA must be between 0 and 10.")
            else:
                current_user.cgpa = None

            if income:
                current_user.annual_family_income = float(income)
                if current_user.annual_family_income < 0:
                    raise ValueError("Family income cannot be negative.")
            else:
                current_user.annual_family_income = None

            db.session.commit()

            flash("Profile saved successfully!", "success")
            return redirect(url_for("auth.profile"))

        except ValueError as error:
            db.session.rollback()
            flash(str(error), "error")

        except Exception:
            db.session.rollback()
            flash("Unable to save profile. Please try again.", "error")

    return render_template(
        "profile.html",
        user=current_user
    )


# LOGIN
@auth.route("/login", methods=["GET", "POST"])
def login():

    if current_user.is_authenticated:
        return redirect(url_for("dashboard"))

    if request.method == "POST":

        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")

        user = User.query.filter_by(email=email).first()

        if user and check_password_hash(user.password, password):

            login_user(user)

            next_page = request.args.get("next")

            if next_page:
                parsed_url = urlparse(next_page)

                if not parsed_url.netloc and not parsed_url.scheme:
                    return redirect(next_page)

            return redirect(url_for("dashboard"))

        flash("Invalid email or password.", "error")

    return render_template("login.html")


# LOGOUT
@auth.route("/logout", methods=["GET", "POST"])
@login_required
def logout():

    logout_user()

    flash("You have logged out successfully.", "success")

    return redirect(url_for("home"))
