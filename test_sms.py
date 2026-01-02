from notifier import AlertManager

# Initialize alert manager
alerter = AlertManager()

# Set Twilio config (replace 'AC_YOUR_ACCOUNT_SID' with actual SID if available)
alerter.set_twilio_config("AC_YOUR_ACCOUNT_SID", "YOUR_AUTH_TOKEN", "+1234567890", "+0987654321")

# Send test SMS
if alerter.sms_enabled:
    alerter._send_twilio("Gun_(Simulated)", 0.92)
    print("Test SMS sent!")
else:
    print("SMS not enabled. Check Twilio credentials.")