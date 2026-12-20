
import os
import sys

BASE_DIR = os.path.dirname(
    os.path.dirname(os.path.abspath(__file__))
)
sys.path.insert(0, BASE_DIR)

from app import app
from database import db
from modules.notifications import Notification
from modules.schemes import Scheme


with app.app_context():

    # STUDENT NOTIFICATIONS
    student_notifications = [
        {
            "title": "National Scholarship Portal 2026-27 Update",
            "department": "Ministry of Education",
            "category": "Education",
            "summary": "The National Scholarship Portal provides scholarship information for the academic year 2026-27. Students should check the official portal for scheme availability and deadlines.",
            "official_url": "https://scholarships.gov.in/"
        },
        {
            "title": "One Time Registration (OTR) for Students",
            "department": "National Scholarship Portal",
            "category": "Education",
            "summary": "One Time Registration is mandatory for students applying through the National Scholarship Portal. Check the official portal for registration instructions.",
            "official_url": "https://scholarships.gov.in/"
        },
        {
            "title": "AICTE Student Scholarship Information",
            "department": "All India Council for Technical Education",
            "category": "Education",
            "summary": "Eligible technical students can explore AICTE scholarship opportunities such as Pragati, Saksham and Swanath.",
            "official_url": "https://scholarships.gov.in/All-Scholarships"
        },
        {
            "title": "Student Scholarship Application Deadline Notice",
            "department": "Ministry of Education",
            "category": "Education",
            "summary": "Scholarship application deadlines differ by scheme. Students should verify the latest application and verification dates on the official portal.",
            "official_url": "https://scholarships.gov.in/All-Scholarships"
        },
        {
            "title": "Scholarship Information for Students with Disabilities",
            "department": "Department of Empowerment of Persons with Disabilities",
            "category": "Education",
            "summary": "Students with disabilities can check available scholarship schemes and application requirements on the National Scholarship Portal.",
            "official_url": "https://scholarships.gov.in/All-Scholarships"
        }
    ]

    for item in student_notifications:
        existing = Notification.query.filter_by(
            title=item["title"]
        ).first()

        if not existing:
            db.session.add(Notification(**item))

    # STUDENT SCHEMES
    student_schemes = [
        {
            "name": "AICTE Pragati Scholarship for Girl Students",
            "department": "All India Council for Technical Education",
            "eligibility": "For eligible girl students pursuing technical education. Check official guidelines for detailed eligibility.",
            "benefits": "Scholarship assistance as specified in the official scheme guidelines.",
            "documents": "Documents specified in the official scholarship guidelines.",
            "application_url": "https://scholarships.gov.in/All-Scholarships",
            "description": "Scholarship opportunity for eligible girl students in technical education.",
            "category": "Education"
        },
        {
            "name": "AICTE Saksham Scholarship",
            "department": "All India Council for Technical Education",
            "eligibility": "For eligible specially abled students pursuing technical education. Check official guidelines.",
            "benefits": "Scholarship assistance as specified in the official scheme guidelines.",
            "documents": "Documents specified in the official scholarship guidelines.",
            "application_url": "https://scholarships.gov.in/All-Scholarships",
            "description": "Scholarship opportunity for eligible specially abled technical students.",
            "category": "Education"
        },
        {
            "name": "National Scholarship for Post Graduate Studies",
            "department": "University Grants Commission",
            "eligibility": "For eligible postgraduate students. Refer to official guidelines for detailed conditions.",
            "benefits": "Financial assistance as specified in the official scheme guidelines.",
            "documents": "Educational records and other documents specified in the official guidelines.",
            "application_url": "https://scholarships.gov.in/All-Scholarships",
            "description": "Scholarship support for eligible postgraduate students.",
            "category": "Education"
        },
        {
            "name": "PM-USP Central Sector Scholarship",
            "department": "Department of Higher Education",
            "eligibility": "For eligible college and university students subject to official scheme conditions.",
            "benefits": "Scholarship assistance according to the official scheme guidelines.",
            "documents": "Documents specified in the official scholarship guidelines.",
            "application_url": "https://scholarships.gov.in/All-Scholarships",
            "description": "Merit-based scholarship scheme for eligible college and university students.",
            "category": "Education"
        },
        {
            "name": "AICTE Swanath Scholarship",
            "department": "All India Council for Technical Education",
            "eligibility": "For eligible students covered by the official Swanath scheme conditions.",
            "benefits": "Scholarship assistance as specified in the official scheme guidelines.",
            "documents": "Documents specified in the official scholarship guidelines.",
            "application_url": "https://scholarships.gov.in/All-Scholarships",
            "description": "Scholarship opportunity for eligible technical students.",
            "category": "Education"
        }
    ]

    for item in student_schemes:
        existing = Scheme.query.filter_by(
            name=item["name"]
        ).first()

        if not existing:
            db.session.add(Scheme(**item))

    db.session.commit()

    print("Student notifications and schemes added successfully!")
