"""Certificate Generator - Local Web App (no email)."""

from flask import Flask, render_template, request, jsonify, send_file, session
import pandas as pd
import time
import os
from io import BytesIO
import json
import zipfile

from excel_parser import get_participants, row_to_placeholders, DEFAULT_COLUMN_MAP, PLACEHOLDER_COLUMNS
from cert_generator import generate_certificate_pdf, get_template_size, _template_to_image

app = Flask(__name__)
app.secret_key = os.urandom(24)  # For session management

# Temporary storage for uploaded files and fonts (in-memory for simplicity)
_file_storage: dict[str, bytes] = {}
_font_storage: dict[str, bytes] = {}


def replace_in_text(text: str, placeholders: dict) -> str:
    """Replace placeholders in text."""
    for k, v in placeholders.items():
        text = text.replace(k, v)
    return text


@app.route("/")
def index():
    """Main page."""
    return render_template("index.html")


@app.route("/api/upload", methods=["POST"])
def upload_files():
    """Handle file uploads and validate."""
    if "template" not in request.files or "excel" not in request.files:
        return jsonify({"error": "Both template and Excel files are required"}), 400

    template_file = request.files["template"]
    excel_file = request.files["excel"]
    font_file = request.files.get("font")

    if template_file.filename == "" or excel_file.filename == "":
        return jsonify({"error": "Both files must be selected"}), 400

    template_bytes = template_file.read()
    excel_bytes = excel_file.read()

    # Validate Excel
    participants, err = get_participants(excel_bytes)
    if err:
        return jsonify({"error": err}), 400

    # Get template size
    try:
        width, height = get_template_size(template_bytes)
        default_x = width / 2 - 100
        default_y = height * 0.45
    except Exception as e:
        return jsonify({"error": f"Could not read template: {e}"}), 400

    # Store in session and temp storage
    session_id = session.get("id", os.urandom(16).hex())
    session["id"] = session_id
    session["participants"] = participants.to_dict("records")
    session["template_width"] = width
    session["template_height"] = height
    session["default_x"] = default_x
    session["default_y"] = default_y
    
    # Store template bytes in memory (for local app, this is fine)
    _file_storage[session_id] = template_bytes

    # Optional custom font
    if font_file and font_file.filename:
        _font_storage[session_id] = font_file.read()
    else:
        _font_storage.pop(session_id, None)

    return jsonify({
        "success": True,
        "participant_count": len(participants),
        "participants": participants.head(10).to_dict("records"),
        "template_width": width,
        "template_height": height,
        "default_x": default_x,
        "default_y": default_y,
    })


@app.route("/api/template-preview", methods=["GET"])
def template_preview():
    """Return a PNG preview of the first page of the template."""
    session_id = session.get("id")
    if not session_id or session_id not in _file_storage:
        return "No template uploaded", 400

    template_bytes = _file_storage[session_id]
    img = _template_to_image(template_bytes)
    buf = BytesIO()
    img.save(buf, format="PNG")
    buf.seek(0)
    return send_file(buf, mimetype="image/png")


@app.route("/api/preview", methods=["POST"])
def preview_certificate():
    """Generate preview certificate."""
    data = request.json
    name_x = float(data.get("name_x", 0))
    name_y = float(data.get("name_y", 0))
    font_size = int(data.get("font_size", 48))
    font_family = data.get("font_family", "system-helvetica")
    font_bold = bool(data.get("font_bold", False))
    font_italic = bool(data.get("font_italic", False))
    font_underline = bool(data.get("font_underline", False))

    session_id = session.get("id")
    if not session_id or session_id not in _file_storage or "participants" not in session:
        return jsonify({"error": "Please upload files first"}), 400

    template_bytes = _file_storage[session_id]
    participants = pd.DataFrame(session["participants"])

    if len(participants) == 0:
        return jsonify({"error": "No participants found"}), 400

    row = participants.iloc[0]
    placeholders = row_to_placeholders(row)
    font_bytes = _font_storage.get(session_id)
    pdf_bytes = generate_certificate_pdf(
        template_bytes,
        placeholders,
        name_x,
        name_y,
        font_size,
        font_family=font_family,
        bold=font_bold,
        italic=font_italic,
        underline=font_underline,
        extra_positions=None,
        custom_font_bytes=font_bytes,
    )

    return send_file(
        BytesIO(pdf_bytes),
        mimetype="application/pdf",
        as_attachment=True,
        download_name=f"preview_{row['Name'].replace(' ', '_')}.pdf"
    )


@app.route("/api/generate", methods=["POST"])
def generate_certificates():
    """Generate certificates and return them as a ZIP file (no email)."""
    data = request.json or {}
    name_x = float(data.get("name_x", 0))
    name_y = float(data.get("name_y", 0))
    font_size = int(data.get("font_size", 48))
    font_family = data.get("font_family", "system-helvetica")
    font_bold = bool(data.get("font_bold", False))
    font_italic = bool(data.get("font_italic", False))
    font_underline = bool(data.get("font_underline", False))

    session_id = session.get("id")
    if not session_id or session_id not in _file_storage or "participants" not in session:
        return jsonify({"error": "Please upload files first"}), 400

    template_bytes = _file_storage[session_id]
    font_bytes = _font_storage.get(session_id)
    participants = pd.DataFrame(session["participants"])

    if participants.empty:
        return jsonify({"error": "No participants found"}), 400

    # Build ZIP in memory
    buf = BytesIO()
    with zipfile.ZipFile(buf, mode="w", compression=zipfile.ZIP_DEFLATED) as zf:
        for _, row in participants.iterrows():
            placeholders = row_to_placeholders(row)
            name = str(row["Name"])

            try:
                pdf_bytes = generate_certificate_pdf(
                    template_bytes,
                    placeholders,
                    name_x,
                    name_y,
                    font_size,
                    font_family=font_family,
                    bold=font_bold,
                    italic=font_italic,
                    underline=font_underline,
                    extra_positions=None,
                    custom_font_bytes=font_bytes,
                )
            except Exception as e:
                return jsonify({"error": f"Failed generating certificate for {name}: {e}"}), 500

            safe_name = "".join(c for c in name if c.isalnum() or c in ("_", "-")) or "certificate"
            filename = f"{safe_name}.pdf"
            zf.writestr(filename, pdf_bytes)

    buf.seek(0)
    return send_file(
        buf,
        mimetype="application/zip",
        as_attachment=True,
        download_name="certificates.zip",
    )


if __name__ == "__main__":
    app.run(debug=True, host="127.0.0.1", port=5000)
