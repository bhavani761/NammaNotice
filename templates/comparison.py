
from flask import Blueprint, render_template, request
from difflib import unified_diff

comparison = Blueprint("comparison", __name__)


@comparison.route("/changes", methods=["GET", "POST"])
def compare_notifications():
    old_text = ""
    new_text = ""
    changes = None

    if request.method == "POST":
        old_text = request.form.get("old_text", "")
        new_text = request.form.get("new_text", "")

        if old_text.strip() and new_text.strip():
            old_lines = old_text.splitlines()
            new_lines = new_text.splitlines()

            changes = list(unified_diff(
                old_lines,
                new_lines,
                fromfile="Old Notification",
                tofile="New Notification",
                lineterm=""
            ))

    return render_template(
        "comparison.html",
        old_text=old_text,
        new_text=new_text,
        changes=changes
    )
