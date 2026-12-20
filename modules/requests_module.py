
from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_required, current_user
from database import db
from datetime import datetime


requests_bp = Blueprint("requests", __name__)


class CitizenRequest(db.Model):

    id = db.Column(db.Integer, primary_key=True)

    user_id = db.Column(
        db.Integer,
        db.ForeignKey("user.id"),
        nullable=False
    )

    title = db.Column(db.String(200), nullable=False)

    department = db.Column(db.String(150), nullable=False)

    description = db.Column(db.Text, nullable=False)

    status = db.Column(
        db.String(50),
        default="Created",
        nullable=False
    )

    created_at = db.Column(
        db.DateTime,
        default=datetime.utcnow,
        nullable=False
    )


@requests_bp.route("/requests", methods=["GET", "POST"])
@login_required
def create_request():

    if request.method == "POST":

        title = request.form.get("title", "").strip()
        department = request.form.get("department", "").strip()
        description = request.form.get("description", "").strip()

        # Validate empty fields
        if not title or not department or not description:

            flash("Please fill all fields.", "error")

            return redirect(url_for("requests.create_request"))

        # Validate field lengths
        if len(title) > 200:

            flash("Request title must be below 200 characters.", "error")

            return redirect(url_for("requests.create_request"))

        if len(department) > 150:

            flash("Invalid department name.", "error")

            return redirect(url_for("requests.create_request"))

        if len(description) > 5000:

            flash("Description must be below 5000 characters.", "error")

            return redirect(url_for("requests.create_request"))

        citizen_request = CitizenRequest(
            user_id=current_user.id,
            title=title,
            department=department,
            description=description,
            status="Created"
        )

        try:

            db.session.add(citizen_request)
            db.session.commit()

            flash(
                f"Request submitted successfully! Request ID: {citizen_request.id}",
                "success"
            )

            return redirect(url_for("requests.track_requests"))

        except Exception as error:

            db.session.rollback()

            print("Citizen Request Error:", error)

            flash(
                "Unable to submit your request. Please try again.",
                "error"
            )

            return redirect(url_for("requests.create_request"))

    return render_template("requests.html")


@requests_bp.route("/track")
@login_required
def track_requests():

    all_requests = CitizenRequest.query.filter_by(
        user_id=current_user.id
    ).order_by(
        CitizenRequest.created_at.desc()
    ).all()

    return render_template(
        "track.html",
        requests=all_requests
    )
