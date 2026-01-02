from notifier import AlertManager

# Initialize alert manager
alerter = AlertManager()

# Set Twilio config (replace 'AC_YOUR_ACCOUNT_SID' with actual SID if available)
alerter.set_twilio_config("AC3117caa382b9b01635a8a33a898f5da0", "e13727b9c9e9728c9c32981140b974a8", "+12344077699", "+919334733191")

# Send test SMS
if alerter.sms_enabled:
    alerter._send_twilio("Gun_(Simulated)", 0.92)
    print("Test SMS sent!")
else:
    print("SMS not enabled. Check Twilio credentials.")