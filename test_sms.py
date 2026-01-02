from notifier import AlertManager
from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()

# Initialize alert manager
alerter = AlertManager()

# Set Twilio config from environment
alerter.set_twilio_config(
    os.getenv('TWILIO_ACCOUNT_SID', 'AC_YOUR_ACCOUNT_SID'),
    os.getenv('TWILIO_AUTH_TOKEN', 'YOUR_AUTH_TOKEN'),
    os.getenv('TWILIO_PHONE_NUMBER', '+1234567890'),
    os.getenv('PERSONAL_PHONE', '+0987654321')
)

# Send test SMS
if alerter.sms_enabled:
    alerter._send_twilio("Gun_(Simulated)", 0.92)
    print("Test SMS sent!")
else:
    print("SMS not enabled. Check Twilio credentials.")