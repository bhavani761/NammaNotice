
from app import app
from modules.schemes import Scheme, get_deadline_alerts

with app.app_context():

    print("\n========== ALL SCHEMES ==========\n")

    all_schemes = Scheme.query.all()

    for scheme in all_schemes:
        print("Name:", scheme.name)
        print("Category:", scheme.category)
        print("Deadline:", scheme.application_deadline)
        print("--------------------------------")

    print("\n========== STUDENT SCHEMES ==========\n")

    student_schemes = Scheme.query.filter(
        Scheme.category.ilike("%scholarship%")
    ).all()

    alerts = get_deadline_alerts(student_schemes)

    print("Student schemes found:", len(student_schemes))
    print("Deadline alerts found:", len(alerts))

    for alert in alerts:
        print("\nAlert:", alert)
