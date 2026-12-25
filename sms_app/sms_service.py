import os
import requests

URL = "https://api.textbee.dev/api/v1/gateway/send-sms"

def send_message(phone, message):
    key = os.getenv("TEXTBEE_API_KEY")
    if not key:
        return False, "SMS service is not configured."

    try:
        r = requests.post(
            URL,
            headers={"x-api-key": key},
            json={"recipients": [phone], "message": message},
            timeout=15,
        )
    except requests.RequestException:
        return False, "Cannot reach the SMS provider. Check your internet."

    if r.ok:
        return True, "Message submitted for sending. Delivery is not yet confirmed."

    errors = {
        400: "The provider rejected the request. Check that your phone is linked.",
        401: "Invalid API credentials.",
        429: "SMS limit reached. Try again later.",
    }
    return False, errors.get(r.status_code, "The SMS provider returned an error.")