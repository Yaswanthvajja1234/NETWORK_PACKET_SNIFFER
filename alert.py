
import smtplib
from email.mime.text import MIMEText

def send_email_alert(message, sender_email, sender_password, receiver_email):
    msg = MIMEText(message)
    msg['Subject'] = "Network Alert Triggered"
    msg['From'] = sender_email
    msg['To'] = receiver_email

    try:
        server = smtplib.SMTP("smtp.gmail.com", 587)
        server.starttls()
        server.login(sender_email, sender_password)
        server.sendmail(sender_email, receiver_email, msg.as_string())
        server.quit()
        print("[ALERT] Email sent successfully!")
    except Exception as e:
        print("[ERROR] Email failed:", e)

def log_alert(message):
    with open("alerts.log", "a") as f:
        f.write(message + "\n")
    print("[ALERT LOGGED]", message)
