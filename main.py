import os
import time
import schedule
from google import genai

from twilio.rest import Client

client = genai.Client(api_key="Gemini-API-key")


# Twilio client
twilio_client = Client(
    "twilio SID",
    "Auth-token"
)

def generate_morning_text():
    """Generate AI morning message using Gemini."""
    response = client.models.generate_content(
    model="gemini-2.5-flash",
    contents="Write a short cheerful good morning message with less than 1500 characters."
)


    return response.text

def send_text():
    """Send WhatsApp message."""

    try:
        message_body = generate_morning_text()

        twilio_client.messages.create(
            body=message_body, 
            from_="whatsapp:+14155238886",
            to="whatsapp:+917004223510"
        )

        print("Message sent!")
        print(message_body)

    except Exception as e:
        print("Error:", e)

# Schedule every day at 8 AM
schedule.every().day.at("08:00").do(send_text)

print("AI WhatsApp Bot Running...")

while True:
    schedule.run_pending()
    time.sleep(60)
