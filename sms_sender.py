import os
from dotenv import load_dotenv
from twilio.rest import Client

# Load environment variables
load_dotenv()

# Read credentials from .env
account_sid = os.getenv("TWILIO_ACCOUNT_SID")
auth_token = os.getenv("TWILIO_AUTH_TOKEN")
twilio_phone = os.getenv("TWILIO_PHONE_NUMBER")
emergency_phone = os.getenv("EMERGENCY_PHONE_NUMBER")

# Create Twilio client
client = Client(account_sid, auth_token)


def send_sms():
    try:
        message = client.messages.create(
            body="🚨 Emergency! Secret Code Detected. Please help immediately.",
            from_=twilio_phone,
            to=emergency_phone
        )

        print("✅ SMS Sent Successfully!")
        print("Message SID:", message.sid)

    except Exception as e:
        print("❌ Failed to send SMS")
        print("Error:", e)
