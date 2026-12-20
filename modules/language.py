
from flask import Blueprint, session, redirect, request, url_for

language_bp = Blueprint("language", __name__)

TRANSLATIONS = {
    "English": {
        "welcome": "Welcome to NammaNotice",
        "notifications": "Government Notifications",
        "schemes": "Government Schemes",
        "assistant": "AI Assistant",
        "pdf_reader": "PDF Reader",
        "requests": "Submit a Request",
        "track": "Track Requests",
        "sources": "Government Official Sources",
        "logout": "Logout",
        "dashboard": "Dashboard",
        "open": "Open",
        "notification_desc": "View important government announcements.",
        "scheme_desc": "Explore available government schemes.",
        "pdf_desc": "Upload and read government PDF documents.",
        "request_desc": "Submit a request or report an issue.",
        "track_desc": "Check your submitted request status.",
        "source_desc": "Visit official government information sources.",
        "compare": "Compare Notifications",
        "home": "Home",
        "login": "Login",
        "register": "Register"
    },

    "Kannada": {
        "welcome": "ನಮ್ಮನೋಟಿಸ್‌ಗೆ ಸ್ವಾಗತ",
        "notifications": "ಸರ್ಕಾರಿ ಅಧಿಸೂಚನೆಗಳು",
        "schemes": "ಸರ್ಕಾರಿ ಯೋಜನೆಗಳು",
        "assistant": "AI ಸಹಾಯಕ",
        "pdf_reader": "PDF ಓದುಗ",
        "requests": "ವಿನಂತಿಯನ್ನು ಸಲ್ಲಿಸಿ",
        "track": "ವಿನಂತಿಯ ಸ್ಥಿತಿ ಪರಿಶೀಲಿಸಿ",
        "sources": "ಸರ್ಕಾರದ ಅಧಿಕೃತ ವೆಬ್‌ಸೈಟ್‌ಗಳು",
        "logout": "ಲಾಗ್ ಔಟ್",
        "dashboard": "ಡ್ಯಾಶ್‌ಬೋರ್ಡ್",
        "open": "ತೆರೆಯಿರಿ",
        "notification_desc": "ಪ್ರಮುಖ ಸರ್ಕಾರಿ ಪ್ರಕಟಣೆಗಳನ್ನು ವೀಕ್ಷಿಸಿ.",
        "scheme_desc": "ಲಭ್ಯವಿರುವ ಸರ್ಕಾರಿ ಯೋಜನೆಗಳನ್ನು ಅನ್ವೇಷಿಸಿ.",
        "pdf_desc": "ಸರ್ಕಾರಿ PDF ದಾಖಲೆಗಳನ್ನು ಅಪ್‌ಲೋಡ್ ಮಾಡಿ ಓದಿ.",
        "request_desc": "ವಿನಂತಿಯನ್ನು ಸಲ್ಲಿಸಿ ಅಥವಾ ಸಮಸ್ಯೆಯನ್ನು ವರದಿ ಮಾಡಿ.",
        "track_desc": "ನಿಮ್ಮ ವಿನಂತಿಯ ಸ್ಥಿತಿಯನ್ನು ಪರಿಶೀಲಿಸಿ.",
        "source_desc": "ಸರ್ಕಾರದ ಅಧಿಕೃತ ಮಾಹಿತಿ ವೆಬ್‌ಸೈಟ್‌ಗಳಿಗೆ ಭೇಟಿ ನೀಡಿ.",
        "compare": "ಅಧಿಸೂಚನೆಗಳನ್ನು ಹೋಲಿಸಿ",
        "home": "ಮುಖಪುಟ",
        "login": "ಲಾಗಿನ್",
        "register": "ನೋಂದಣಿ"
    }
}


def translate(key):
    language = session.get("language", "English")

    selected_language = TRANSLATIONS.get(
        language,
        TRANSLATIONS["English"]
    )

    return selected_language.get(
        key,
        TRANSLATIONS["English"].get(key, key)
    )


@language_bp.route("/set-language/<language>")
def set_language(language):

    if language in TRANSLATIONS:
        session["language"] = language

    # Return to the page from which the user changed language.
    return redirect(request.referrer or url_for("home"))
