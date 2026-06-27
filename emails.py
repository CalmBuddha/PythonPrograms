# ---------------------------------------
# EMAILS IN PYTHON
# ---------------------------------------

from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.mime.image import MIMEImage
import smtplib
from string import Template
from pathlib import Path

message = MIMEMultipart()
message['from'] = 'Raju Rao'
message['to'] = 'rohan@gmail.com'
message['subject'] = 'This is a test'

template = Template(Path("resources/template.html").read_text())
body = template.substitute({'name': 'John'})

# message.attach(MIMEText("Body", "plain"))
message.attach(MIMEText(body, "html"))
message.attach(MIMEImage(Path("resources/park.jpg").read_bytes()))

with smtplib.SMTP(host="smtp.gmail.com", port=587) as smtp:
    smtp.ehlo()
    smtp.starttls()
    smtp.login("rohan@gmail.com", "bluesky1234")
    smtp.send_message(message)
    print("Sent successfully")
