import smtplib
from email.message import EmailMessage

msg = EmailMessage()

msg["From"] = "fakeuser@gmail.com"

msg["To"] = "testuser@local.test"

msg["Subject"] = "SMTP test"
msg.set_content("Testowa wiadomosc SMTP")

with smtplib.SMTP("localhost", 587) as server:
    server.set_debuglevel(1)   

    server.login("testuser@local.test", "password")

    server.send_message(msg)
