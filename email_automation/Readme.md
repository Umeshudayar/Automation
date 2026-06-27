# 📧 Email Automation

A beginner-friendly Python script that reads contacts from a CSV file and sends personalized bulk emails using Gmail — automatically!

---

## 📁 Project Structure

```
email_automation/
├── sendemail.py       # Main script
├── Contacts.csv       # Your contacts list
├── .env               # Your secret credentials (DO NOT share)
├── .env.example       # Sample env file (safe to share)
├── .gitignore         # Prevents .env and CSV from going to GitHub
└── README.md          # You are here!
```

---

## ✅ Prerequisites

Make sure you have the following installed:

- Python 3.7 or above → [Download here](https://www.python.org/downloads/)
- pip (comes with Python)
- A Gmail account

---

## ⚙️ Setup — Step by Step

### Step 1: Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/automations.git
cd automations/email_automation
```

---

### Step 2: Install Required Libraries

```bash
pip install python-dotenv
```

> No other external libraries needed! `smtplib`, `csv`, and `email` are all built into Python.

---

### Step 3: Create Your `.env` File

Create a file named `.env` in the `email_automation/` folder:

```env
EMAIL=youremail@gmail.com
PASSWORD=your_app_password_here
```

> ⚠️ **Never share this file or commit it to GitHub!** It's already in `.gitignore`.

---

### Step 4: Generate a Gmail App Password

Gmail does **not** allow your regular password for scripts. You need an **App Password**:

1. Go to your [Google Account](https://myaccount.google.com/)
2. Navigate to **Security**
3. Enable **2-Step Verification** (if not already on)
4. Go to **App Passwords**
5. Select app: **Mail** → Select device: **Windows Computer** → Click **Generate**
6. Copy the 16-character password and paste it in your `.env` file as `PASSWORD`

---

### Step 5: Prepare Your `Contacts.csv`

The CSV file must have exactly these two column headers:

```csv
Name,Email
Umesh,umesh@gmail.com
John,john@example.com
Riya,riya@example.com
```

> ⚠️ Make sure there are no extra spaces in the email column.

---

### Step 6: Customize Your Email (Optional)

Open `sendemail.py` and edit the subject and body:

```python
msg['Subject'] = "Greetings"           # ← Change subject here
body = f"Hello {name} sir, how are you?"  # ← Change body here
```

---

### Step 7: Run the Script

```bash
python sendemail.py
```

### Expected Output:

```
📋 Total valid contacts: 3
✅ Logged in successfully

✅ Sent → Umesh (umesh@gmail.com)
✅ Sent → John (john@example.com)
❌ Failed → Riya (riya@example.com): [error reason]
```

---

## 🔒 Security Best Practices

| Do ✅ | Don't ❌ |
|---|---|
| Use `.env` for credentials | Hardcode email/password in code |
| Add `.env` to `.gitignore` | Commit `.env` to GitHub |
| Use Gmail App Password | Use your actual Gmail password |
| Add `.env.example` to repo | Share your real `.env` file |

---

## 🐛 Common Errors & Fixes

| Error | Fix |
|---|---|
| `Authentication failed` | Use App Password, not your Gmail password |
| `SMTPConnectError` | Check your internet connection |
| `KeyError: 'Email'` | Check CSV column headers — must be exactly `Name` and `Email` |
| `.env not found` | Make sure `.env` file is in the same folder as the script |
| `ModuleNotFoundError: dotenv` | Run `pip install python-dotenv` |

---

## 📚 Libraries Used

| Library | Purpose |
|---|---|
| `smtplib` | Sending emails via SMTP (built-in) |
| `csv` | Reading the contacts file (built-in) |
| `email.mime` | Formatting email content (built-in) |
| `python-dotenv` | Loading credentials from `.env` file |
| `os` | Accessing environment variables (built-in) |

---

## 🚀 Future Improvements

- [ ] Add HTML email support
- [ ] Add attachment support
- [ ] Schedule emails using `schedule` library
- [ ] Add a log file to track sent/failed emails
- [ ] Build a simple UI with Tkinter

---

## 👨‍💻 Author

**Umesh**


---

> 💡 **Tip for beginners:** If something doesn't work, read the error message carefully — it almost always tells you exactly what went wrong!