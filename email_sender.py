"""Send emails with certificate attachments via SMTP."""

import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.mime.application import MIMEApplication
import os
from typing import Optional

from dotenv import load_dotenv

load_dotenv()


def get_smtp_config() -> dict:
    """Load SMTP config from environment."""
    return {
        "host": os.getenv("SMTP_HOST", "smtp.gmail.com"),
        "port": int(os.getenv("SMTP_PORT", "587")),
        "user": os.getenv("SMTP_USER", ""),
        "password": os.getenv("SMTP_PASSWORD", ""),
    }


def has_smtp_credentials() -> bool:
    """Check if SMTP credentials are configured."""
    cfg = get_smtp_config()
    return bool(cfg["user"] and cfg["password"])


def send_certificate_email(
    smtp_host: str,
    smtp_port: int,
    smtp_user: str,
    smtp_password: str,
    to_email: str,
    subject: str,
    body: str,
    pdf_bytes: bytes,
    attachment_name: str = "certificate.pdf",
) -> Optional[str]:
    """
    Send email with PDF attachment.
    Returns None on success, error message on failure.
    """
    msg = MIMEMultipart()
    msg["From"] = smtp_user
    msg["To"] = to_email
    msg["Subject"] = subject

    msg.attach(MIMEText(body, "plain"))
    attachment = MIMEApplication(pdf_bytes, _subtype="pdf")
    attachment.add_header(
        "Content-Disposition",
        "attachment",
        filename=attachment_name,
    )
    msg.attach(attachment)

    try:
        with smtplib.SMTP(smtp_host, smtp_port) as server:
            server.starttls()
            server.login(smtp_user, smtp_password)
            server.sendmail(smtp_user, to_email, msg.as_string())
        return None
    except Exception as e:
        return str(e)
