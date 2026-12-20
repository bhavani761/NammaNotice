
import os
import sys

sys.path.insert(
    0,
    os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
)

from app import app
from database import db
from modules.schemes import Scheme, prepare_scheme_categories


NSP_URL = "https://scholarships.gov.in/All-Scholarships"

SCHOLARSHIPS = [

    {
        "name": "National Scholarship Portal Scholarships",
        "department": "Department of Higher Education",
        "eligibility": (
            "Eligibility varies according to the individual scholarship. "
            "Applicants must satisfy the prescribed academic, income, "
            "category, domicile and other scheme-specific conditions."
        ),
        "education": (
            "School, undergraduate, postgraduate, diploma or other "
            "recognised courses, depending on the selected scholarship."
        ),
        "income": (
            "No common income limit. The annual family income limit "
            "is specified separately for each scholarship."
        ),
        "marks": (
            "No common marks requirement. Previous examination marks, "
            "merit rank or academic performance requirements depend "
            "on the selected scholarship."
        ),
        "benefits": (
            "Financial assistance, tuition fee support or other benefits "
            "according to the individual scholarship guidelines."
        ),
        "documents": (
            "Aadhaar or accepted identity proof, academic marksheets, "
            "bank account details, income certificate and category or "
            "other scheme-specific certificates."
        ),
        "deadline": (
            "No common deadline. Check the selected scholarship on NSP "
            "for its 2026-27 application closing date."
        ),
        "url": NSP_URL
    },

    {
        "name": "AICTE Pragati Scholarship",
        "department": "AICTE",
        "eligibility": (
            "For girl students admitted to the first year of an AICTE-approved "
            "technical degree or diploma course, or the second year through "
            "lateral entry. Maximum two girl children per family are eligible, "
            "subject to the scheme conditions."
        ),
        "education": (
            "First-year AICTE-approved technical degree or diploma course, "
            "or second-year admission through lateral entry."
        ),
        "income": (
            "Annual family income should not exceed Rs. 8 lakh "
            "from all sources."
        ),
        "marks": (
            "No separate universal minimum percentage is stated here. "
            "Selection is subject to the prescribed qualifying examination, "
            "admission and merit conditions in the applicable AICTE guidelines."
        ),
        "benefits": (
            "Financial assistance according to the AICTE Pragati "
            "Scholarship guidelines."
        ),
        "documents": (
            "Family income certificate, admission letter, qualifying "
            "examination marksheet, bank details, Aadhaar or accepted "
            "identity proof and other documents required by NSP."
        ),
        "deadline": (
            "31 December 2026 - student application deadline shown "
            "on the 2026-27 NSP listing. Verify the portal before applying."
        ),
        "url": NSP_URL
    },

    {
        "name": "AICTE Saksham Scholarship",
        "department": "AICTE",
        "eligibility": (
            "For specially-abled students with at least 40% disability "
            "admitted to eligible AICTE-approved technical degree or "
            "diploma courses, subject to scheme conditions."
        ),
        "education": (
            "First-year AICTE-approved technical degree or diploma course, "
            "or second-year admission through lateral entry."
        ),
        "income": (
            "Annual family income should not exceed Rs. 8 lakh "
            "from all sources."
        ),
        "marks": (
            "No separate universal minimum percentage is stated here. "
            "The student must satisfy the qualifying examination, "
            "admission and other conditions in the applicable AICTE guidelines."
        ),
        "benefits": (
            "Financial assistance according to the AICTE Saksham "
            "Scholarship guidelines."
        ),
        "documents": (
            "Disability certificate showing at least 40% disability, "
            "family income certificate, admission proof, qualifying "
            "examination marksheet, bank details and identity proof."
        ),
        "deadline": (
            "31 December 2026 - student application deadline shown "
            "on the 2026-27 NSP listing. Verify the portal before applying."
        ),
        "url": NSP_URL
    },

    {
        "name": "PM-USP Central Sector Scholarship",
        "department": "Department of Higher Education",
        "eligibility": (
            "Fresh applicants must be above the 80th percentile of successful "
            "Class 12 candidates in their respective board and stream. "
            "They must pursue regular higher education, meet the income "
            "limit and not receive another scholarship or fee reimbursement."
        ),
        "education": (
            "Regular undergraduate or postgraduate degree courses, including "
            "eligible professional courses in recognised institutions. "
            "Correspondence, distance-mode and diploma courses are not eligible."
        ),
        "income": (
            "Annual family income should not exceed Rs. 4.5 lakh."
        ),
        "marks": (
            "Fresh applicants: above the 80th percentile in the relevant "
            "Class 12 board and stream; this is not a fixed percentage. "
            "Renewal: at least 50% marks in the annual examination and "
            "at least 75% attendance."
        ),
        "benefits": (
            "Scholarship assistance according to PM-USP Central Sector "
            "Scheme guidelines."
        ),
        "documents": (
            "Class 12 marksheet, family income certificate for fresh applicants, "
            "bank account details and other documents required by NSP."
        ),
        "deadline": (
            "31 December 2026 - student application deadline shown "
            "on the 2026-27 NSP listing."
        ),
        "url": NSP_URL
    },

    {
        "name": "Post Matric Scholarship",
        "department": "Social Welfare Department",
        "eligibility": (
            "This record describes the SC Post-Matric Scholarship example. "
            "It is for eligible Indian students belonging to the Scheduled "
            "Caste community studying after Class 10. Other Post-Matric "
            "schemes for OBC, ST, minorities and other groups have different rules."
        ),
        "education": (
            "Recognised post-matric or post-secondary courses, generally "
            "from Class 11 onwards, subject to the applicable scheme "
            "and approved course list."
        ),
        "income": (
            "For the central SC Post-Matric Scholarship example, "
            "annual parental or guardian income should not exceed "
            "Rs. 2.5 lakh. Verify the applicable scheme guidelines."
        ),
        "marks": (
            "No single universal minimum percentage is specified here. "
            "The student must satisfy the previous examination, admission, "
            "course and academic progression conditions of the applicable scheme."
        ),
        "benefits": (
            "Eligible compulsory non-refundable fees and maintenance "
            "allowance according to the applicable Post-Matric scheme rules."
        ),
        "documents": (
            "Scheduled Caste certificate, family income certificate, "
            "previous examination marksheet, admission proof, bank details "
            "and other documents required by the state or central scheme."
        ),
        "deadline": (
            "Varies by scholarship, state and academic year. Check the "
            "specific 2026-27 Post-Matric scheme on NSP or the state portal."
        ),
        "url": NSP_URL
    },

    {
        "name": "AICTE Swanath Scholarship",
        "department": "AICTE",
        "eligibility": (
            "For eligible orphan students, students whose parent or parents "
            "died due to COVID-19, or wards of Armed Forces or Central "
            "Paramilitary Forces personnel martyred in action, subject to "
            "the applicable AICTE scheme conditions."
        ),
        "education": (
            "First-year AICTE-approved technical degree or diploma course, "
            "or second-year admission through lateral entry, subject to "
            "the applicable scheme guidelines."
        ),
        "income": (
            "Annual family income should not exceed Rs. 8 lakh "
            "from all sources."
        ),
        "marks": (
            "No separate universal minimum percentage is stated here. "
            "The applicant must satisfy the qualifying examination, "
            "admission and other conditions in the applicable AICTE guidelines."
        ),
        "benefits": (
            "Financial assistance according to AICTE Swanath "
            "Scholarship guidelines."
        ),
        "documents": (
            "Relevant death certificate or service certificate, family "
            "income certificate, admission proof, qualifying examination "
            "marksheet, bank details and identity proof."
        ),
        "deadline": (
            "31 December 2026 - student application deadline shown "
            "on the 2026-27 NSP listing. Verify the portal before applying."
        ),
        "url": NSP_URL
    }
]


with app.app_context():

    db.create_all()
    prepare_scheme_categories()

    added = 0
    updated = 0

    for item in SCHOLARSHIPS:

        scheme = Scheme.query.filter_by(
            name=item["name"]
        ).first()

        if scheme is None:

            scheme = Scheme(
                name=item["name"],
                department=item["department"],
                eligibility=item["eligibility"],
                benefits=item["benefits"],
                documents=item["documents"]
            )

            db.session.add(scheme)
            added += 1

        else:
            updated += 1

        scheme.department = item["department"]
        scheme.eligibility = item["eligibility"]
        scheme.education_qualification = item["education"]
        scheme.family_income_limit = item["income"]
        scheme.minimum_marks = item["marks"]
        scheme.benefits = item["benefits"]
        scheme.documents = item["documents"]
        scheme.application_deadline = item["deadline"]
        scheme.application_url = item["url"]
        scheme.category = "Education"

    db.session.commit()

    print("\nScholarship database updated successfully!")
    print("New scholarships added:", added)
    print("Existing scholarships updated:", updated)
    print("Total scholarship records:", len(SCHOLARSHIPS))

    print("\nUpdated scholarship details:")

    for item in SCHOLARSHIPS:
        print("\nScholarship:", item["name"])
        print("Education:", item["education"])
        print("Income:", item["income"])
        print("Marks:", item["marks"])
        print("Deadline:", item["deadline"])
