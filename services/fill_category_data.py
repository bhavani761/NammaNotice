
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app import app
from database import db

from modules.notifications import Notification
from modules.schemes import Scheme, prepare_scheme_categories


# Each category must have at least 6 records.

DATA = {
    "student": {
        "category": "Education",
        "notifications": [
            ("National Scholarship Portal Information",
             "Education Department",
             "Information about scholarships available through the National Scholarship Portal.",
             "https://scholarships.gov.in/"),

            ("AICTE Scholarship Information",
             "AICTE",
             "Information about student scholarship opportunities and application procedures.",
             "https://www.aicte-india.org/"),

            ("Post Matric Scholarship Information",
             "Education Department",
             "Information for students interested in post-matric scholarship programmes.",
             "https://scholarships.gov.in/"),

            ("Central Sector Scholarship Information",
             "Education Department",
             "Information about the Central Sector Scheme of Scholarships for students.",
             "https://scholarships.gov.in/"),

            ("Student Scholarship Application Guidance",
             "Education Department",
             "Students can check scholarship eligibility, documents and application instructions on the official portal.",
             "https://scholarships.gov.in/"),

            ("Higher Education Scholarship Information",
             "Education Department",
             "Information about financial assistance opportunities for higher education.",
             "https://www.education.gov.in/")
        ],
        "schemes": [
            ("National Scholarship Portal Scholarships",
             "Education Department",
             "Eligibility depends on the individual scholarship.",
             "Scholarship assistance as specified by the selected programme.",
             "Check the selected scholarship requirements on the official portal.",
             "https://scholarships.gov.in/",
             "Scholarship programmes listed on the National Scholarship Portal."),

            ("AICTE Pragati Scholarship",
             "AICTE",
             "For eligible girl students pursuing approved technical education programmes.",
             "Financial assistance according to current scheme guidelines.",
             "Check the current AICTE notification for required documents.",
             "https://www.aicte-india.org/",
             "Scholarship information for eligible girl students."),

            ("AICTE Saksham Scholarship",
             "AICTE",
             "For eligible students with disabilities pursuing approved technical education.",
             "Financial assistance according to scheme guidelines.",
             "Check the official AICTE guidelines.",
             "https://www.aicte-india.org/",
             "Scholarship information for eligible students with disabilities."),

            ("PM-USP Central Sector Scholarship",
             "Education Department",
             "Eligibility is based on the current official scheme guidelines.",
             "Scholarship assistance for eligible students.",
             "Check the official scholarship portal.",
             "https://scholarships.gov.in/",
             "Central Sector scholarship information."),

            ("Post Matric Scholarship",
             "Education Department",
             "Eligibility depends on the applicable state or central programme.",
             "Educational financial assistance according to scheme rules.",
             "Check the official portal for the applicable programme.",
             "https://scholarships.gov.in/",
             "Information about post-matric scholarship opportunities."),

            ("AICTE Swanath Scholarship",
             "AICTE",
             "For students meeting the current AICTE scheme conditions.",
             "Financial assistance according to scheme guidelines.",
             "Check the latest AICTE notification.",
             "https://www.aicte-india.org/",
             "Scholarship information for eligible students.")
        ]
    },

    "farmer": {
        "category": "Agriculture",
        "notifications": [
            ("PM-KISAN Registration Information",
             "Agriculture Department",
             "Information about PM-KISAN registration and beneficiary services.",
             "https://pmkisan.gov.in/"),

            ("Crop Insurance Information",
             "Agriculture Department",
             "Farmers can check crop insurance information and available services.",
             "https://pmfby.gov.in/"),

            ("Soil Health Card Information",
             "Agriculture Department",
             "Information about soil testing and Soil Health Cards.",
             "https://soilhealth.dac.gov.in/"),

            ("Kisan Credit Card Information",
             "Agriculture Department",
             "Information about the Kisan Credit Card facility. Contact the participating bank for conditions.",
             "https://www.myscheme.gov.in/"),

            ("Agriculture Department Services",
             "Agriculture Department",
             "Farmers can explore government agriculture services and programme information.",
             "https://agricoop.nic.in/"),

            ("Farmer Welfare Scheme Information",
             "Agriculture Department",
             "Information about farmer welfare programmes and application guidance.",
             "https://www.myscheme.gov.in/")
        ],
        "schemes": [
            ("PM-KISAN",
             "Agriculture Department",
             "Eligibility is subject to the official PM-KISAN guidelines and exclusions.",
             "Income support as defined by the scheme.",
             "Check the official portal for required documents.",
             "https://pmkisan.gov.in/",
             "Central government income-support scheme information for eligible farmers."),

            ("Pradhan Mantri Fasal Bima Yojana",
             "Agriculture Department",
             "Eligibility depends on notified crops, areas and current scheme rules.",
             "Crop insurance protection according to scheme conditions.",
             "Check the official portal for documents and enrolment details.",
             "https://pmfby.gov.in/",
             "Crop insurance scheme information."),

            ("Soil Health Card Scheme",
             "Agriculture Department",
             "Farmers can check availability through the relevant agriculture services.",
             "Soil health information and recommendations.",
             "Contact the local agriculture office for details.",
             "https://soilhealth.dac.gov.in/",
             "Information about soil testing and soil health cards."),

            ("Kisan Credit Card",
             "Agriculture Department",
             "Eligibility and credit approval depend on the participating bank.",
             "Agricultural credit facilities subject to bank conditions.",
             "Contact the bank for its document checklist.",
             "https://www.myscheme.gov.in/",
             "Information about agricultural credit facilities."),

            ("Agriculture Infrastructure Fund",
             "Agriculture Department",
             "Eligibility depends on the applicant category and current guidelines.",
             "Financing support according to scheme conditions.",
             "Check the official scheme portal.",
             "https://agriinfra.dac.gov.in/",
             "Information about agriculture infrastructure financing."),

            ("PM-KUSUM Scheme",
             "New and Renewable Energy Department",
             "Eligibility depends on the scheme component and state implementation.",
             "Support for eligible solar agriculture installations.",
             "Check the official guidelines and state implementation details.",
             "https://mnre.gov.in/",
             "Information about solar energy support for agriculture.")
        ]
    },

    "pensioner": {
        "category": "Pension",
        "notifications": [
            ("Senior Citizen Welfare Information",
             "Social Welfare Department",
             "Information about welfare services available to senior citizens.",
             "https://socialjustice.gov.in/"),

            ("Digital Life Certificate Information",
             "Pension Department",
             "Pensioners can learn about digital life certificate services.",
             "https://jeevanpramaan.gov.in/"),

            ("National Social Assistance Programme Information",
             "Social Welfare Department",
             "Information about social assistance and pension programmes.",
             "https://nsap.nic.in/"),

            ("Senior Citizen Helpline Information",
             "Social Justice Department",
             "Information about support and assistance services for senior citizens.",
             "https://socialjustice.gov.in/"),

            ("Pension Application Guidance",
             "Social Welfare Department",
             "Check the relevant state pension portal for application procedures and eligibility.",
             "https://www.myscheme.gov.in/"),

            ("Jeevan Pramaan Service Information",
             "Pension Department",
             "Information about digital submission of life certificates.",
             "https://jeevanpramaan.gov.in/")
        ],
        "schemes": [
            ("Atal Vayo Abhyuday Yojana",
             "Social Justice Department",
             "Eligibility depends on the current programme guidelines.",
             "Support for eligible senior citizen welfare activities.",
             "Check the official guidelines for details.",
             "https://socialjustice.gov.in/",
             "Senior citizen welfare programme information."),

            ("Indira Gandhi National Old Age Pension Scheme",
             "Social Welfare Department",
             "Eligibility depends on age, income and applicable government guidelines.",
             "Pension assistance according to programme rules.",
             "Check the official NSAP portal.",
             "https://nsap.nic.in/",
             "Information about old-age pension assistance."),

            ("Jeevan Pramaan",
             "Pension Department",
             "Available to pensioners covered by the applicable digital life certificate service.",
             "Digital life certificate submission facility.",
             "Check the official portal for authentication requirements.",
             "https://jeevanpramaan.gov.in/",
             "Digital life certificate service for pensioners."),

            ("Senior Citizen Welfare Services",
             "Social Justice Department",
             "Eligibility depends on the individual welfare service.",
             "Access to applicable senior citizen welfare services.",
             "Check the official department website.",
             "https://socialjustice.gov.in/",
             "Information about senior citizen welfare services."),

            ("National Social Assistance Programme",
             "Social Welfare Department",
             "Eligibility depends on the relevant pension component and official rules.",
             "Social assistance according to programme conditions.",
             "Check the official NSAP portal.",
             "https://nsap.nic.in/",
             "Information about national social assistance programmes."),

            ("Rashtriya Vayoshri Yojana",
             "Social Justice Department",
             "Eligibility is subject to current scheme guidelines.",
             "Assistance for eligible senior citizens as specified by the programme.",
             "Check the official department website.",
             "https://socialjustice.gov.in/",
             "Information about assistance for eligible senior citizens.")
        ]
    },

    "small_business_owner": {
        "category": "Business",
        "notifications": [
            ("MSME Udyam Registration Information",
             "MSME Department",
             "Business owners can check MSME registration information.",
             "https://udyamregistration.gov.in/"),

            ("PMEGP Application Information",
             "MSME Department",
             "Information about the Prime Minister's Employment Generation Programme.",
             "https://www.kviconline.gov.in/pmegpeportal/"),

            ("MUDRA Loan Information",
             "Financial Services Department",
             "Information about loans for eligible micro and small business activities.",
             "https://www.mudra.org.in/"),

            ("Startup India Registration Information",
             "Commerce and Industry Department",
             "Information about Startup India registration and support.",
             "https://www.startupindia.gov.in/"),

            ("MSME Government Services",
             "MSME Department",
             "Explore government services and information for micro, small and medium enterprises.",
             "https://msme.gov.in/"),

            ("Business Loan Scheme Information",
             "Financial Services Department",
             "Business owners can explore available loan programmes and their conditions.",
             "https://www.myscheme.gov.in/")
        ],
        "schemes": [
            ("Udyam Registration",
             "MSME Department",
             "For businesses meeting the current MSME classification requirements.",
             "MSME registration and access to applicable benefits.",
             "Check the official portal for registration requirements.",
             "https://udyamregistration.gov.in/",
             "Official MSME registration service."),

            ("Prime Minister's Employment Generation Programme",
             "MSME Department",
             "Eligibility depends on applicant type and current programme rules.",
             "Credit-linked support for eligible new enterprises.",
             "Check the official PMEGP portal.",
             "https://www.kviconline.gov.in/pmegpeportal/",
             "Information about the PMEGP programme."),

            ("Pradhan Mantri MUDRA Yojana",
             "Financial Services Department",
             "Loan eligibility and approval depend on the lending institution.",
             "Credit facilities for eligible micro enterprises.",
             "Contact a participating lender for its document checklist.",
             "https://www.mudra.org.in/",
             "Information about MUDRA business loans."),

            ("Stand-Up India",
             "Financial Services Department",
             "Eligibility depends on the current scheme guidelines.",
             "Bank loans for eligible greenfield enterprises.",
             "Check the official portal for conditions.",
             "https://www.standupmitra.in/",
             "Information about the Stand-Up India scheme."),

            ("Startup India Initiative",
             "Commerce and Industry Department",
             "Recognition depends on the current Startup India eligibility criteria.",
             "Access to applicable startup support and services.",
             "Check the official Startup India portal.",
             "https://www.startupindia.gov.in/",
             "Government initiative information for startups."),

            ("Credit Guarantee Scheme for Micro and Small Enterprises",
             "MSME Department",
             "Eligibility depends on lender assessment and current scheme rules.",
             "Credit guarantee support as specified by the scheme.",
             "Check the official CGTMSE website.",
             "https://www.cgtmse.in/",
             "Information about credit guarantee support for eligible enterprises.")
        ]
    },

    "citizen": {
        "category": "Digital Services",
        "notifications": [
            ("DigiLocker Digital Documents Information",
             "Digital India",
             "Citizens can access information about digital document services.",
             "https://www.digilocker.gov.in/"),

            ("National Government Services Information",
             "Government Services",
             "Explore government services through the National Portal of India.",
             "https://www.india.gov.in/"),

            ("Aadhaar Online Services Information",
             "UIDAI",
             "Information about Aadhaar-related online services.",
             "https://uidai.gov.in/"),

            ("Public Grievance Registration Information",
             "Public Grievances Department",
             "Citizens can learn how to submit and track public grievances.",
             "https://pgportal.gov.in/"),

            ("Digital India Services Information",
             "Digital India",
             "Information about digital services provided by government departments.",
             "https://www.digitalindia.gov.in/"),

            ("MyScheme Government Benefits Information",
             "Government Services",
             "Citizens can explore government schemes using the MyScheme portal.",
             "https://www.myscheme.gov.in/")
        ],
        "schemes": [
            ("Pradhan Mantri Jan-Dhan Yojana",
             "Financial Services Department",
             "Eligibility and account conditions are governed by the official guidelines.",
             "Access to eligible financial inclusion services.",
             "Contact a participating bank for required documents.",
             "https://pmjdy.gov.in/",
             "Financial inclusion scheme information."),

            ("DigiLocker Service",
             "Digital India",
             "Available to users who complete the required account setup and authentication.",
             "Digital storage and access to supported documents.",
             "Check the official portal for account requirements.",
             "https://www.digilocker.gov.in/",
             "Digital document service information."),

            ("Ayushman Bharat PM-JAY",
             "Health and Family Welfare Department",
             "Eligibility is determined using the official beneficiary criteria.",
             "Health coverage for eligible beneficiaries under scheme rules.",
             "Check beneficiary eligibility on the official portal.",
             "https://pmjay.gov.in/",
             "Information about the PM-JAY health assurance scheme."),

            ("Digital India Programme",
             "Digital India",
             "Services have their own eligibility and access conditions.",
             "Access to supported digital government services.",
             "Check the relevant official service portal.",
             "https://www.digitalindia.gov.in/",
             "Information about digital government services."),

            ("Public Grievance Redressal Service",
             "Public Grievances Department",
             "Citizens can use the portal according to its submission rules.",
             "Online grievance submission and tracking.",
             "Check the official portal for submission instructions.",
             "https://pgportal.gov.in/",
             "Government public grievance service information."),

            ("MyScheme Government Scheme Finder",
             "Government Services",
             "Citizens can search for schemes and review each scheme's eligibility.",
             "Information about government schemes and application procedures.",
             "Check the individual scheme's official application portal.",
             "https://www.myscheme.gov.in/",
             "Government scheme discovery and information service.")
        ]
    }
}


with app.app_context():

    # Make sure the Scheme category column exists.
    prepare_scheme_categories()

    for role, data in DATA.items():

        category = data["category"]

        # Add notifications until this category has at least 6.
        notification_count = Notification.query.filter_by(
            category=category
        ).count()

        for title, department, summary, url in data["notifications"]:

            if notification_count >= 6:
                break

            exists = Notification.query.filter_by(
                title=title,
                category=category
            ).first()

            if not exists:
                notification = Notification(
                    title=title,
                    department=department,
                    category=category,
                    summary=summary,
                    official_url=url
                )

                db.session.add(notification)
                db.session.commit()
                notification_count += 1

        # Add schemes until this category has at least 6.
        scheme_count = Scheme.query.filter_by(
            category=category
        ).count()

        for item in data["schemes"]:

            if scheme_count >= 6:
                break

            name, department, eligibility, benefits, documents, url, description = item

            exists = Scheme.query.filter_by(
                name=name,
                category=category
            ).first()

            if not exists:
                scheme = Scheme(
                    name=name,
                    department=department,
                    eligibility=eligibility,
                    benefits=benefits,
                    documents=documents,
                    application_url=url,
                    description=description,
                    category=category
                )

                db.session.add(scheme)
                db.session.commit()
                scheme_count += 1

        print(
            role,
            "| Notifications:", notification_count,
            "| Schemes:", scheme_count
        )

    print("\nAll categories checked successfully!")
