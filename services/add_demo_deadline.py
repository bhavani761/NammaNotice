
from app import app
from database import db
from modules.schemes import Scheme


with app.app_context():

    scheme = Scheme.query.filter(
        db.func.lower(Scheme.name).like("%aicte pragati%")
    ).first()

    if scheme:

        scheme.application_deadline = "15 December 2026"
        scheme.category = "Scholarship"

        db.session.commit()

        print("\nDemo deadline added successfully!")
        print("Scheme:", scheme.name)
        print("Deadline:", scheme.application_deadline)
        print("Category:", scheme.category)

    else:
        print("AICTE Pragati Scholarship was not found.")
        print("Check your existing scheme records.")
