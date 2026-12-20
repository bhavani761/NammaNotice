
from flask import Blueprint, render_template

sources_bp = Blueprint("sources", __name__)

GOVERNMENT_SOURCES = [
    {
        "name": "Integrated Government Online Directory",
        "category": "All Government Departments",
        "level": "Central and State",
        "url": "https://igod.gov.in/"
    },
    {
        "name": "National Portal of India",
        "category": "Government Announcements and Services",
        "level": "Central",
        "url": "https://www.india.gov.in/"
    },
    {
        "name": "Ministries and Departments Directory",
        "category": "Central Government",
        "level": "Central",
        "url": "https://igod.gov.in/ug/E002/organizations"
    },
    {
        "name": "National Scholarship Portal",
        "category": "Education and Scholarships",
        "level": "Central",
        "url": "https://scholarships.gov.in/"
    },
    {
        "name": "PM-KISAN",
        "category": "Agriculture and Farmers",
        "level": "Central",
        "url": "https://pmkisan.gov.in/"
    },
    {
        "name": "Karnataka Seva One",
        "category": "Citizen Services",
        "level": "Karnataka",
        "url": "https://sevaone.karnataka.gov.in/"
    },
    {
        "name": "Karnataka School Education Department",
        "category": "Education",
        "level": "Karnataka",
        "url": "https://schooleducation.karnataka.gov.in/en"
    },
    {
        "name": "Karnataka Higher Education Department",
        "category": "Higher Education",
        "level": "Karnataka",
        "url": "https://hed.karnataka.gov.in/en"
    },
    {
        "name": "Karnataka Agriculture Department",
        "category": "Agriculture",
        "level": "Karnataka",
        "url": "https://raitamitra.karnataka.gov.in/"
    },
    {
        "name": "Karnataka Labour Department",
        "category": "Employment and Labour",
        "level": "Karnataka",
        "url": "https://labour.karnataka.gov.in/english"
    }
]


@sources_bp.route("/sources")
def government_sources():
    return render_template(
        "sources.html",
        sources=GOVERNMENT_SOURCES
    )
