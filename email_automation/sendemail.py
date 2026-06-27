import smtplib
import csv
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from dotenv import load_dotenv
import os

load_dotenv()

sender_email = os.getenv("EMAIL")
password = os.getenv("PASSWORD")

# Pehle saari contacts load karo aur validate karo
contacts = []
with open('Contacts.csv', 'r') as file:
    reader = csv.DictReader(file)
    for data in reader:
        email = data['Email'].strip()
        name = data['Name'].strip()

        if "@" not in email or "." not in email:  # better validation
            print(f"⚠️  Skipping invalid email: {email}")
            continue

        contacts.append({"email": email, "name": name})

print(f"📋 Total valid contacts: {len(contacts)}")

# Ek baar connect, sab ko bhejo
with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
    server.login(sender_email, password)
    print("✅ Logged in successfully\n")

    for contact in contacts:
        try:
            msg = MIMEMultipart()
            msg['From'] = sender_email
            msg['To'] = contact['email']
            msg['Subject'] = "Greetings"
            body = f"Hello {contact['name']} sir, how are you?"
            msg.attach(MIMEText(body, 'plain'))

            server.send_message(msg)
            print(f"✅ Sent → {contact['name']} ({contact['email']})")

        except Exception as e:
            print(f"❌ Failed → {contact['name']} ({contact['email']}): {e}")
            continue