from typing import Optional

def send_sms(phone: str, message: str) -> bool:
    """
    Send SMS using Twilio
    In production, integrate with Twilio API
    """
    try:
        # Mock implementation - in production use Twilio
        print(f"SMS sent to {phone}")
        print(f"Message: {message}")
        
        # Actual implementation would be:
        # from twilio.rest import Client
        # 
        # account_sid = os.environ.get('TWILIO_ACCOUNT_SID')
        # auth_token = os.environ.get('TWILIO_AUTH_TOKEN')
        # client = Client(account_sid, auth_token)
        # 
        # message = client.messages.create(
        #     body=message,
        #     from_=os.environ.get('TWILIO_PHONE_NUMBER'),
        #     to=phone
        # )
        
        return True
    except Exception as e:
        print(f"Failed to send SMS: {str(e)}")
        return False
