
from flask import Blueprint, render_template
from flask_login import current_user
from database import db
from datetime import datetime

notifications = Blueprint("notifications", __name__)


class Notification(db.Model):

    id = db.Column(db.Integer, primary_key=True)

    title = db.Column(db.String(200), nullable=False)

    department = db.Column(db.String(150), nullable=False)

    category = db.Column(db.String(100), nullable=False)

    summary = db.Column(db.Text, nullable=False)

    official_url = db.Column(db.String(500))

    published_at = db.Column(
        db.DateTime,
        default=datetime.utcnow
    )


# Categories allowed for each user role
ROLE_CATEGORIES = {

    "student": [
        "Education",
        "Scholarship",
        "Student"
    ],

    "farmer": [
        "Agriculture",
        "Farming",
        "Farmer"
    ],

    "pensioner": [
        "Pension",
        "Senior Citizen",
        "Social Welfare"
    ],

    "small_business_owner": [
        "Business",
        "MSME",
        "Commerce"
    ],

    "citizen": [
        "Digital Services",
        "General",
        "Citizen"
    ]

}


@notifications.route("/notifications")
def notification_list():

    # Logged-in users see notifications for their own role
    if current_user.is_authenticated:

        user_role = current_user.role

        allowed_categories = ROLE_CATEGORIES.get(
            user_role,
            []
        )

        if allowed_categories:

            user_notifications = Notification.query.filter(
                db.func.lower(Notification.category).in_(
                    [category.lower() for category in allowed_categories]
                )
            ).order_by(
                Notification.published_at.desc()
            ).all()

        else:
            user_notifications = []

    else:

        # Guest users can view all notifications
        user_notifications = Notification.query.order_by(
            Notification.published_at.desc()
        ).all()

    return render_template(
        "notifications.html",
        notifications=user_notifications
    )
