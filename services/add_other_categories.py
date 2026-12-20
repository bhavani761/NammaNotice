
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


# Each record is added only once.
with app.app_context():

    notifications_data = [
        # FARMERS
        {
            "title": "PM-KISAN Farmer Information",
            "department": "Ministry of Agriculture",
            "category": "Agriculture",
            "summary": "Farmers can check beneficiary status, e-KYC requirements and installment information on the official PM-KISAN portal.",
            "official_url": "https://pmkisan.gov.in/"
        },
        {
            "title": "Crop Insurance Information",
            "department": "Ministry of Agriculture",
            "category": "Agriculture",
            "summary": "Farmers can explore crop insurance, calculate premiums and report crop-loss grievances through the PMFBY portal.",
            "official_url": "https://pmfby.gov.in/"
        },

        # PENSIONERS
        {
            "title": "Senior Citizen Welfare Information",
            "department": "Ministry of Social Justice and Empowerment",
            "category": "Pension",
            "summary": "Explore government support and welfare information for senior citizens through the Atal Vayo Abhyuday Yojana.",
            "official_url": "https://www.india.gov.in/category/benefits-social-development/subcategory/senior-citizens"
        },
        {
            "title": "Digital Life Certificate Information",
            "department": "Department of Pension and Pensioners' Welfare",
            "category": "Pension",
            "summary": "Pensioners can learn about Jeevan Pramaan and digital life certificate services.",
            "official_url": "https://jeevanpramaan.gov.in/"
        },

        # SMALL BUSINESS OWNERS
        {
            "title": "MSME Udyam Registration Information",
            "department": "Ministry of MSME",
            "category": "Business",
            "summary": "Small business owners can check the official free and paperless Udyam registration process.",
            "official_url": "https://udyamregistration.gov.in/"
        },
        {
            "title": "PMEGP Business Application Information",
            "department": "Ministry of MSME",
            "category": "Business",
            "summary": "Explore the Prime Minister's Employment Generation Programme and its official application process.",
            "official_url": "https://www.kviconline.gov.in/pmegpeportal/"
        },

        # GENERAL CITIZENS
        {
            "title": "DigiLocker Digital Documents Information",
            "department": "Ministry of Electronics and IT",
            "category": "Digital Services",
            "summary": "Citizens can access, store and share authentic digital documents through DigiLocker.",
            "official_url": "https://www.digilocker.gov.in/"
        },
        {
            "title": "National Government Services Information",
            "department": "Government of India",
            "category": "Digital Services",
            "summary": "Explore online government services from Central and State Government departments.",
            "official_url": "https://services.india.gov.in/"
        }
    ]

    schemes_data = [
        # FARMERS
        {
            "name": "Pradhan Mantri Fasal Bima Yojana",
            "department": "Ministry of Agriculture",
            "eligibility": "Eligibility depends on notified crops, areas and applicable scheme guidelines.",
            "benefits": "Crop insurance protection according to scheme conditions.",
            "documents": "Documents and details required by the official application process.",
            "application_url": "https://pmfby.gov.in/",
            "description": "Agriculture crop insurance information for farmers.",
            "category": "Agriculture"
        },
        {
            "name": "PM-KISAN",
            "department": "Ministry of Agriculture",
            "eligibility": "Eligible landholding farmer families subject to official exclusion rules.",
            "benefits": "Financial assistance of Rs. 6,000 per year in three installments, subject to eligibility.",
            "documents": "Aadhaar, bank details and land records as applicable.",
            "application_url": "https://pmkisan.gov.in/",
            "description": "Farmer income support scheme.",
            "category": "Agriculture"
        },

        # PENSIONERS
        {
            "name": "Atal Vayo Abhyuday Yojana",
            "department": "Ministry of Social Justice and Empowerment",
            "eligibility": "For senior citizens aged 60 and above, subject to the relevant programme guidelines.",
            "benefits": "Support for dignified, healthy and active ageing through programme components.",
            "documents": "Documents depend on the particular programme or service.",
            "application_url": "https://www.india.gov.in/category/benefits-social-development/subcategory/senior-citizens",
            "description": "Senior citizen welfare and social support information.",
            "category": "Pension"
        },
        {
            "name": "Jeevan Pramaan Digital Life Certificate",
            "department": "Department of Pension and Pensioners' Welfare",
            "eligibility": "For eligible government pensioners.",
            "benefits": "Digital life certificate service for pensioners.",
            "documents": "Required identity and pension details as specified by the official service.",
            "application_url": "https://jeevanpramaan.gov.in/",
            "description": "Digital pension life certificate service.",
            "category": "Pension"
        },

        # SMALL BUSINESS OWNERS
        {
            "name": "Udyam Registration",
            "department": "Ministry of MSME",
            "eligibility": "For eligible micro, small and medium enterprises under official classification rules.",
            "benefits": "Official MSME registration and certificate.",
            "documents": "Aadhaar and other linked information as applicable to the enterprise.",
            "application_url": "https://udyamregistration.gov.in/",
            "description": "Free MSME registration information for small business owners.",
            "category": "Business"
        },
        {
            "name": "Prime Minister's Employment Generation Programme",
            "department": "Ministry of MSME",
            "eligibility": "Eligibility depends on applicant, project and official PMEGP guidelines.",
            "benefits": "Credit-linked support for eligible new micro-enterprise projects.",
            "documents": "Documents required by the official PMEGP application process.",
            "application_url": "https://www.kviconline.gov.in/pmegpeportal/",
            "description": "Employment generation and small business support programme.",
            "category": "Business"
        },

        # GENERAL CITIZENS
        {
            "name": "Pradhan Mantri Jan-Dhan Yojana",
            "department": "Department of Financial Services",
            "eligibility": "Citizens can check account-opening and eligibility requirements through official banking channels.",
            "benefits": "Access to banking and financial inclusion services subject to scheme rules.",
            "documents": "Identity and address documents as required by the bank.",
            "application_url": "https://pmjdy.gov.in/",
            "description": "General citizen financial inclusion information.",
            "category": "Digital Services"
        },
        {
            "name": "DigiLocker Digital Document Service",
            "department": "Ministry of Electronics and IT",
            "eligibility": "Citizens can register subject to the official DigiLocker requirements.",
            "benefits": "Access, storage and sharing of authentic digital documents.",
            "documents": "Details required for account registration and verification.",
            "application_url": "https://www.digilocker.gov.in/",
            "description": "Digital government service for citizens.",
            "category": "Digital Services"
        }
    ]

    added_notifications = 0
    added_schemes = 0

    for item in notifications_data:
        existing = Notification.query.filter_by(
            title=item["title"]
        ).first()

        if not existing:
            db.session.add(Notification(**item))
            added_notifications += 1

    for item in schemes_data:
        existing = Scheme.query.filter_by(
            name=item["name"]
        ).first()

        if not existing:
            db.session.add(Scheme(**item))
            added_schemes += 1

    db.session.commit()

    print("Other category data added successfully!")
    print("Notifications added:", added_notifications)
    print("Schemes added:", added_schemes)
