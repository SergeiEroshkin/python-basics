"""Send a test email over SMTP using credentials from the environment.

Set SMTP_USERNAME, SMTP_PASSWORD and SMTP_RECIPIENT before running.
Credentials must never be hard-coded: the previous version contained a
real password, which remains in git history and must be rotated.
"""

import os
import smtplib
from email.message import EmailMessage


def send_test_email():
    username = os.environ["SMTP_USERNAME"]
    password = os.environ["SMTP_PASSWORD"]
    recipient = os.environ["SMTP_RECIPIENT"]
    host = os.environ.get("SMTP_HOST", "smtp.mail.ru")
    port = int(os.environ.get("SMTP_PORT", "587"))

    message = EmailMessage()
    message["Subject"] = "Test SMTP"
    message["From"] = username
    message["To"] = recipient
    message.set_content("Test message sent from email_sender.py")

    with smtplib.SMTP(host, port, timeout=30) as smtp:
        smtp.ehlo()
        smtp.starttls()
        smtp.login(username, password)
        smtp.send_message(message)


if __name__ == "__main__":
    send_test_email()
