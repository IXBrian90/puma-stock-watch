import os, smtplib
from email.message import EmailMessage

url = os.environ["URL"]
test = os.environ.get("TEST") == "true"
subject = "🚨🚨 Hey! Puma Shoes Has Stocks NOW! (UK 4.5) 🚨🚨"
if test:
    subject = "(TEST) " + subject

msg = EmailMessage()
msg["Subject"] = subject
msg["From"] = f"Puma Stock Watch <{os.environ['GMAIL_USER']}>"
msg["To"] = os.environ.get("ALERT_TO") or os.environ["GMAIL_USER"]
note = "This is only a test. UK 4.5 is still out of stock." if test else "UK 4.5 is back in stock. Go go go!"
msg.set_content(f"{note}\n\nBuy here: {url}\n")
msg.add_alternative(f"""\
<div style="font-family:Arial,sans-serif;text-align:center;padding:24px">
  <p style="font-size:22px;font-weight:bold">🚨 {note} 🚨</p>
  <a href="{url}" style="display:inline-block;background:#d10000;color:#fff;font-size:22px;font-weight:bold;padding:16px 32px;border-radius:10px;text-decoration:none">👉 TAP HERE TO BUY NOW</a>
  <p style="font-size:13px;color:#666;margin-top:20px">{url}</p>
</div>""", subtype="html")

with smtplib.SMTP_SSL("smtp.gmail.com", 465) as s:
    s.login(os.environ["GMAIL_USER"], os.environ["GMAIL_APP_PASSWORD"].replace(" ", ""))
    s.send_message(msg)
print("Email sent to", msg["To"])
