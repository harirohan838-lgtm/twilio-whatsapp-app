from flask import Flask
from twilio.rest import Client
import os

app = Flask(__name__)

@app.route('/')
def home():

    account_sid = "AC2b8592bc926e849e27905d673e7f493a"
    auth_token = "60c00c16f478780932ab58e6c4f0adb7"

    client = Client(account_sid, auth_token)

    message = client.messages.create(
        from_='whatsapp:+14155238886',
        body='Hello from Render Cloud 🚀',
        to='whatsapp:+919791073075'
    )

    return f"Message Sent! SID: {message.sid}"