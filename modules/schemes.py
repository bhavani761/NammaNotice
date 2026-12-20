
import re
from datetime import date, datetime

from flask import Blueprint, render_template, flash, redirect, url_for
from flask_login import current_user, login_required
from sqlalchemy import inspect, text

from database import db


schemes = Blueprint("schemes", __name__)


# -----------------------------------------
# SCHEME DATABASE MODEL
# -----------------------------------------

class Scheme(db.Model):
    id = db.Column(db.Integer, primary_key=True)

    name = db.Column(db.String(200), nullable=False)
    department = db.Column(db.String(150), nullable=False)

    eligibility = db.Column(db.Text, nullable=False)
    benefits = db.Column(db.Text, nullable=False)
    documents = db.Column(db.Text)

    education_qualification = db.Column(db.String(200))
    family_income_limit = db.Column(db.String(100))
    minimum_marks = db.Column(db.String(100))

    application_deadline = db.Column(db.String(200))
    application_url = db.Column(db.String(500))

    description = db.Column(db.Text)
    category = db.Column(db.String(100))


# -----------------------------------------
# ROLE-BASED CATEGORIES
# -----------------------------------------

ROLE_CATEGORIES = {
    "student": [
        "education",
        "scholarship",
        "student"
    ],
    "farmer": [
        "agriculture",
        "farming",
        "farmer"
    ],
    "pensioner": [
        "pension",
        "senior citizen",
        "social welfare"
    ],
    "small_business_owner": [
        "business",
        "msme",
        "commerce"
    ],
    "citizen": [
        "digital services",
        "general",
        "citizen"
    ]
}


# -----------------------------------------
# DATABASE COLUMN CHECK
# -----------------------------------------

def prepare_scheme_categories():
    try:
        inspector = inspect(db.engine)

        if not inspector.has_table("scheme"):
            return

        columns = [
            column["name"]
            for column in inspector.get_columns("scheme")
        ]

        if "category" not in columns:
            db.session.execute(
                text("ALTER TABLE scheme ADD COLUMN category VARCHAR(100)")
            )

        if "application_deadline" not in columns:
            db.session.execute(
                text("ALTER TABLE scheme ADD COLUMN application_deadline VARCHAR(200)")
            )

        db.session.commit()

    except Exception as error:
        db.session.rollback()
        print("Scheme column check:", error)


# -----------------------------------------
# AUTOMATIC CATEGORY CLASSIFICATION
# -----------------------------------------

def classify_scheme(scheme):
    content = " ".join([
        scheme.name or "",
        scheme.description or "",
        scheme.department or ""
    ]).lower()

    if any(word in content for word in [
        "scholarship", "student", "education",
        "college", "school", "aicte"
    ]):
        return "Scholarship"

    if any(word in content for word in [
        "farmer", "agriculture", "crop",
        "irrigation", "kusum", "kisan"
    ]):
        return "Agriculture"

    if any(word in content for word in [
        "pension", "senior citizen", "old age"
    ]):
        return "Pension"

    if any(word in content for word in [
        "business", "msme", "entrepreneur",
        "startup", "commerce"
    ]):
        return "Business"

    if any(word in content for word in [
        "citizen", "digital service", "public service"
    ]):
        return "Citizen"

    return "General"


def update_missing_categories():
    try:
        all_schemes = Scheme.query.all()

        for scheme in all_schemes:
            if not (scheme.category or "").strip():
                scheme.category = classify_scheme(scheme)

        db.session.commit()

    except Exception as error:
        db.session.rollback()
        print("Category update error:", error)


# -----------------------------------------
# DEADLINE DATE PARSER
# -----------------------------------------

def parse_deadline(value):
    if not value:
        return None

    value = str(value).strip()

    formats = [
        "%Y-%m-%d",
        "%d-%m-%Y",
        "%d/%m/%Y",
        "%d.%m.%Y",
        "%d %B %Y",
        "%d %b %Y",
        "%B %d, %Y",
        "%b %d, %Y"
    ]

    for date_format in formats:
        try:
            return datetime.strptime(
                value,
                date_format
            ).date()
        except ValueError:
            continue

    # Extract a date from descriptive text.
    patterns = [
        r"\b\d{1,2}\s+[A-Za-z]+\s+\d{4}\b",
        r"\b\d{1,2}[-/.]\d{1,2}[-/.]\d{4}\b",
        r"\b[A-Za-z]+\s+\d{1,2},\s*\d{4}\b"
    ]

    for pattern in patterns:
        matches = re.findall(pattern, value)

        if len(matches) == 1:
            for date_format in formats:
                try:
                    return datetime.strptime(
                        matches[0],
                        date_format
                    ).date()
                except ValueError:
                    continue

    return None


# -----------------------------------------
# DEADLINE STATUS
# -----------------------------------------

def get_deadline_info(value):
    if not value:
        return {
            "status": "Not Published",
            "message": "Official deadline has not been published.",
            "days_remaining": None,
            "deadline_date_display": "Not announced"
        }

    lower_value = str(value).lower()

    no_deadline_phrases = [
        "no common deadline",
        "no deadline",
        "not applicable",
        "check the portal"
    ]

    if any(
        phrase in lower_value
        for phrase in no_deadline_phrases
    ):
        return {
            "status": "Not Published",
            "message": "Check the official portal for the application deadline.",
            "days_remaining": None,
            "deadline_date_display": str(value)
        }

    deadline = parse_deadline(value)

    if deadline is None:
        return {
            "status": "Not Published",
            "message": "Please verify the deadline on the official portal.",
            "days_remaining": None,
            "deadline_date_display": str(value)
        }

    today = date.today()
    remaining = (deadline - today).days

    if remaining < 0:
        status = "Expired"
        message = "Application deadline has passed."

    elif remaining == 0:
        status = "Closing Soon"
        message = "Last date is today!"

    elif remaining <= 7:
        status = "Closing Soon"
        message = f"{remaining} day(s) remaining."

    elif remaining <= 30:
        status = "Upcoming"
        message = f"{remaining} day(s) remaining."

    else:
        status = "Open"
        message = f"{remaining} day(s) remaining."

    return {
        "status": status,
        "message": message,
        "days_remaining": remaining,
        "deadline_date_display": deadline.strftime("%d %B %Y")
    }


# -----------------------------------------
# ATTACH DEADLINE INFORMATION TO SCHEME
# -----------------------------------------

def attach_deadline_info(scheme):
    info = get_deadline_info(
        scheme.application_deadline
    )

    scheme.deadline_status = info["status"]
    scheme.deadline_message = info["message"]
    scheme.days_remaining = info["days_remaining"]
    scheme.deadline_date_display = info["deadline_date_display"]

    return info


# -----------------------------------------
# GET DEADLINE ALERTS
# -----------------------------------------

def get_deadline_alerts(scheme_list):
    alerts = []

    for scheme in scheme_list:
        info = attach_deadline_info(scheme)

        if info["status"] in [
            "Expired",
            "Closing Soon",
            "Upcoming"
        ]:
            alerts.append({
                "id": scheme.id,
                "name": scheme.name,
                "department": scheme.department,
                "status": info["status"],
                "message": info["message"],
                "deadline": info["deadline_date_display"],
                "application_url": scheme.application_url
            })

    return alerts


# -----------------------------------------
# DEMO DEADLINE FALLBACK
# -----------------------------------------

def get_demo_deadline_alert():
    """
    Shows one clearly labelled demo alert if the
    current user's category has no deadline alerts.

    This is test data, not an official deadline.
    """

    demo_scheme = Scheme.query.filter(
        Scheme.name.ilike(
            "%AICTE Pragati Scholarship for Girl Students%"
        )
    ).first()

    if not demo_scheme:
        return []

    info = get_deadline_info(
        demo_scheme.application_deadline
    )

    if info["status"] not in [
        "Expired",
        "Closing Soon",
        "Upcoming"
    ]:
        return []

    return [{
        "id": demo_scheme.id,
        "name": demo_scheme.name,
        "department": demo_scheme.department,
        "status": info["status"],
        "message": (
            "DEMO ALERT — "
            + info["message"]
            + " This is sample testing data, not a verified official deadline."
        ),
        "deadline": info["deadline_date_display"],
        "application_url": demo_scheme.application_url
    }]


# -----------------------------------------
# SCHOLARSHIP ELIGIBILITY HELPERS
# -----------------------------------------

def parse_income_limit(value):
    if not value:
        return None

    text_value = str(value).lower().replace(",", "")

    match = re.search(r"(\d+(?:\.\d+)?)", text_value)

    if not match:
        return None

    amount = float(match.group(1))

    if "crore" in text_value:
        amount *= 10000000
    elif "lakh" in text_value:
        amount *= 100000
    elif "thousand" in text_value:
        amount *= 1000

    return amount


def parse_marks_requirement(value):
    if not value:
        return None

    text_value = str(value).lower()

    match = re.search(r"(\d+(?:\.\d+)?)", text_value)

    if not match:
        return None

    return float(match.group(1))


def check_scholarship_eligibility(scheme, user):
    reasons = []
    missing = []

    income_limit = parse_income_limit(
        scheme.family_income_limit
    )

    user_income = getattr(
        user,
        "annual_family_income",
        None
    )

    if income_limit is not None:
        if user_income in [None, ""]:
            missing.append("Annual family income")
        else:
            try:
                if float(user_income) > income_limit:
                    reasons.append(
                        "Your family income is above the listed limit."
                    )
            except (ValueError, TypeError):
                missing.append("Valid annual family income")

    marks_limit = parse_marks_requirement(
        scheme.minimum_marks
    )

    user_marks = getattr(
        user,
        "previous_percentage",
        None
    )

    if marks_limit is not None:
        if user_marks in [None, ""]:
            missing.append("Previous academic percentage")
        else:
            try:
                if float(user_marks) < marks_limit:
                    reasons.append(
                        "Your academic percentage is below the listed requirement."
                    )
            except (ValueError, TypeError):
                missing.append("Valid academic percentage")

    qualification = (
        scheme.education_qualification or ""
    ).strip()

    if qualification:
        missing.append(
            "Verify your education qualification manually: "
            + qualification
        )

    if scheme.eligibility:
        missing.append(
            "Review the complete eligibility conditions on the official notification."
        )

    if reasons:
        status = "Not Eligible"

    elif missing:
        status = "More Information Required"

    else:
        status = "Eligible"

    return {
        "status": status,
        "reasons": reasons,
        "missing": missing
    }


# -----------------------------------------
# SCHEMES PAGE
# -----------------------------------------

@schemes.route("/schemes")
def scheme_list():

    prepare_scheme_categories()
    update_missing_categories()

    if current_user.is_authenticated:

        allowed_categories = ROLE_CATEGORIES.get(
            current_user.role,
            []
        )

        # Trim category spaces and ignore case.
        user_schemes = Scheme.query.filter(
            db.func.lower(
                db.func.trim(Scheme.category)
            ).in_(allowed_categories)
        ).order_by(
            Scheme.id.desc()
        ).all()

        # Student fallback: include scholarship records
        # even if their database category is incorrectly labelled.
        if current_user.role == "student":
            scholarship_schemes = Scheme.query.filter(
                Scheme.name.ilike("%scholarship%")
            ).all()

            existing_ids = {
                scheme.id for scheme in user_schemes
            }

            for scheme in scholarship_schemes:
                if scheme.id not in existing_ids:
                    user_schemes.append(scheme)

    else:
        user_schemes = Scheme.query.order_by(
            Scheme.id.desc()
        ).all()

    deadline_alerts = get_deadline_alerts(
        user_schemes
    )

    # Ensure at least one visible alert.
    # Fallback is explicitly labelled DEMO.
    if not deadline_alerts:
        deadline_alerts = get_demo_deadline_alert()

    return render_template(
        "schemes.html",
        schemes=user_schemes,
        deadline_alerts=deadline_alerts,
        deadline_alert_count=len(deadline_alerts)
    )


# -----------------------------------------
# SCHOLARSHIP ELIGIBILITY ROUTE
# -----------------------------------------

@schemes.route(
    "/scholarship/<int:scheme_id>/eligibility"
)
@login_required
def check_eligibility(scheme_id):

    if current_user.role != "student":
        flash(
            "This feature is available for student accounts.",
            "warning"
        )
        return redirect(url_for("schemes.scheme_list"))

    scheme = Scheme.query.get_or_404(scheme_id)

    result = check_scholarship_eligibility(
        scheme,
        current_user
    )

    return render_template(
        "scholarship_eligibility.html",
        scheme=scheme,
        result=result,
        eligibility_result=result
    )
