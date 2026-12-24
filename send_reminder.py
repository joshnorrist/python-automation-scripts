import smtplib
from email.mime.text import MIMEText
msg = MIMEText("Reminder: submit your report.")
msg["Subject"] = "Reminder"
msg["From"] = "me@example.com"
msg["To"] = "you@example.com"
with smtplib.SMTP("smtp.example.com", 587) as s:
    s.starttls(); s.login("me@example.com", "password"); s.send_message(msg)
