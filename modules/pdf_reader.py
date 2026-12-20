
from flask import Blueprint, render_template, request
import pymupdf

pdf_reader_bp = Blueprint("pdf_reader", __name__)


@pdf_reader_bp.route("/pdf-reader", methods=["GET", "POST"])
def pdf_reader():

    extracted_text = ""
    filename = ""
    error = ""

    if request.method == "POST":

        uploaded_file = request.files.get("pdf_file")

        if not uploaded_file or not uploaded_file.filename:
            error = "Please select a PDF file."

        elif not uploaded_file.filename.lower().endswith(".pdf"):
            error = "Only PDF files are allowed."

        else:
            try:
                filename = uploaded_file.filename

                pdf_bytes = uploaded_file.read(
                    10 * 1024 * 1024 + 1
                )

                if len(pdf_bytes) > 10 * 1024 * 1024:
                    error = "PDF file must be smaller than 10 MB."

                else:
                    with pymupdf.open(
                        stream=pdf_bytes,
                        filetype="pdf"
                    ) as document:

                        if document.is_encrypted:
                            error = "Password-protected PDFs are not supported."

                        elif len(document) > 100:
                            error = "PDF must contain no more than 100 pages."

                        else:
                            pages = []

                            for page_number, page in enumerate(
                                document,
                                start=1
                            ):
                                page_text = page.get_text("text").strip()

                                if page_text:
                                    pages.append(
                                        f"--- Page {page_number} ---\n{page_text}"
                                    )

                            extracted_text = "\n\n".join(pages)

                            if not extracted_text:
                                error = (
                                    "No selectable text found. "
                                    "This PDF may be scanned. OCR is not "
                                    "included yet."
                                )

            except Exception:
                error = (
                    "Unable to read this PDF. "
                    "Please upload a valid PDF."
                )

    return render_template(
        "pdf_reader.html",
        extracted_text=extracted_text,
        filename=filename,
        error=error
    )
