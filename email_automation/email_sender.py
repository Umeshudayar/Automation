import smtplib
import csv
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from dotenv import load_dotenv
import os

load_dotenv()

sender_email = os.getenv("EMAIL")
password = os.getenv("PASSWORD")

# SMTP connection BAHAR rakho — ek baar connect, sab ko bhejo
with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
    server.login(sender_email, password)
    print("✅ Logged in successfully")

    with open('Contacts.csv', 'r') as file:
        reader = csv.DictReader(file)

        for data in reader:
            email = data['Email']
            name = data['Name']

            try:
                msg = MIMEMultipart()
                msg['From'] = sender_email
                msg['To'] = email
                msg['Subject'] = f"Hello {name}!"
                body = f"Hello {name} sir, how are you?"
                msg.attach(MIMEText(body, 'plain'))

                server.send_message(msg)
                print(f"✅ Email sent to {name} ({email})")

            except Exception as e:
                print(f"❌ Failed to send to {name} ({email}): {e}")
                continue  # ek fail ho toh baki ko bhejta rahe