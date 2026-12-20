
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager

# Database connection
db = SQLAlchemy()

# User login management
login_manager = LoginManager()

# Login configuration
login_manager.login_view = "auth.login"

login_manager.login_message = "Please login to continue."
login_manager.login_message_category = "warning"

# Protect authenticated sessions
login_manager.session_protection = "strong"
