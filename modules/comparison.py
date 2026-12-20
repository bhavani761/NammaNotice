
from flask import Blueprint, render_template, request
from difflib import unified_diff

comparison = Blueprint("comparison", __name__)


@comparison.route("/changes", methods=["GET", "POST"])
def compare_notifications():

    old_text = ""
    new_text = ""
    changes = None
    error = ""

    if request.method == "POST":

        old_text = request.form.get("old_text", "").strip()
        new_text = request.form.get("new_text", "").strip()

        if not old_text or not new_text:

            error = "Please enter both old and new notification text."

        elif len(old_text) > 15000 or len(new_text) > 15000:

            error = "Each notification must be below 15000 characters."

        elif old_text == new_text:

            changes = []

        else:

            changes = list(unified_diff(
                old_text.splitlines(),
                new_text.splitlines(),
                fromfile="Old Notification",
                tofile="New Notification",
                lineterm=""
            ))

    return render_template(
        "comparison.html",
        old_text=old_text,
        new_text=new_text,
        changes=changes,
        error=error
    )
