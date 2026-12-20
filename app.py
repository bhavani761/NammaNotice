
from flask import Flask, render_template
from flask_login import login_required, current_user

from config import Config
from database import db, login_manager

# Import all modules
from modules.auth import auth
from modules.notifications import notifications
from modules.schemes import (
    schemes,
    Scheme,
    get_deadline_alerts
)
from modules.assistant import assistant
from modules.comparison import comparison
from modules.requests_module import requests_bp
from modules.sources import sources_bp
from modules.pdf_reader import pdf_reader_bp
from modules.language import language_bp, translate


# Create Flask application
app = Flask(__name__)

# Load configuration
app.config.from_object(Config)


# Initialize database and login manager
db.init_app(app)
login_manager.init_app(app)


# Register blueprints
app.register_blueprint(auth)
app.register_blueprint(notifications)
app.register_blueprint(schemes)
app.register_blueprint(assistant)
app.register_blueprint(comparison)
app.register_blueprint(requests_bp)
app.register_blueprint(sources_bp)
app.register_blueprint(pdf_reader_bp)
app.register_blueprint(language_bp)


# Make translation function available in Jinja templates
app.jinja_env.globals["t"] = translate


# Public homepage
@app.route("/")
def home():
    return render_template("index.html")


# Protected dashboard with personalized deadline alerts
@app.route("/dashboard")
@login_required
def dashboard():

    deadline_alerts = []

    if current_user.role == "student":

        # Get student-related schemes
        student_schemes = Scheme.query.filter(
            db.func.lower(Scheme.category).in_(
                ["education", "scholarship", "student"]
            )
        ).all()

        # Fallback: search scholarship names if category query is empty
        if not student_schemes:
            student_schemes = Scheme.query.filter(
                Scheme.name.ilike("%scholarship%")
            ).all()

        # Generate deadline alerts
        deadline_alerts = get_deadline_alerts(student_schemes)

    return render_template(
        "dashboard.html",
        deadline_alerts=deadline_alerts
    )


# Health check
@app.route("/health")
def health():
    return {
        "status": "success",
        "message": "NammaNotice is running!"
    }


# Create database tables
with app.app_context():
    db.create_all()


# Run application
if __name__ == "__main__":
    app.run(debug=True)
