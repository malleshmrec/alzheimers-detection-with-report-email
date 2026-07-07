import smtplib
from email.message import EmailMessage

def send_email(receiver_email, patient_name, pdf_path):
    sender_email = "projectalzheimers437@gmail.com"
    app_password = "bthackigjkfwbfcv"

    msg = EmailMessage()
    msg["Subject"] = "Alzheimer's Disease Prediction Report"
    msg["From"] = sender_email
    msg["To"] = receiver_email

    msg.set_content(f"""
Hello {patient_name},

Your Alzheimer's Disease prediction report is attached.

Regards,
Alzheimer Detection System
""")

    # Attach PDF
    with open(pdf_path, "rb") as f:
        msg.add_attachment(
            f.read(),
            maintype="application",
            subtype="pdf",
            filename="Alzheimer_Report.pdf"
        )

    with smtplib.SMTP("smtp.gmail.com", 587) as server:
        server.starttls()
        server.login(sender_email, app_password)
        server.send_message(msg)

    print("✅ Email with PDF sent successfully!")