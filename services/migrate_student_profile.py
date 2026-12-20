
from sqlalchemy import inspect, text
from app import app
from database import db


def migrate_student_profile():

    new_columns = {
        "date_of_birth": "VARCHAR(10)",
        "gender": "VARCHAR(30)",
        "phone": "VARCHAR(15)",
        "address": "VARCHAR(300)",
        "village_city": "VARCHAR(100)",
        "taluk": "VARCHAR(100)",
        "district": "VARCHAR(100)",
        "state": "VARCHAR(100)",
        "pincode": "VARCHAR(10)",
        "college_name": "VARCHAR(200)",
        "university": "VARCHAR(200)",
        "course": "VARCHAR(150)",
        "current_year": "VARCHAR(50)",
        "previous_percentage": "FLOAT",
        "cgpa": "FLOAT",
        "annual_family_income": "FLOAT",
        "social_category": "VARCHAR(50)"
    }

    with app.app_context():

        inspector = inspect(db.engine)

        if not inspector.has_table("user"):
            print("ERROR: User table does not exist.")
            print("Register a user first, then run this migration.")
            return

        existing_columns = {
            column["name"]
            for column in inspector.get_columns("user")
        }

        added_count = 0

        for column_name, column_type in new_columns.items():

            if column_name not in existing_columns:

                sql = text(
                    f'ALTER TABLE "user" '
                    f'ADD COLUMN "{column_name}" {column_type}'
                )

                db.session.execute(sql)

                print(f"Added: {column_name}")
                added_count += 1

            else:
                print(f"Already exists: {column_name}")

        db.session.commit()

        print("\nStudent profile migration completed!")
        print(f"New columns added: {added_count}")


if __name__ == "__main__":
    migrate_student_profile()
