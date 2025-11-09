from typing import Optional, Dict

def send_email(to: str, subject: str, body: str, template: Optional[str] = None, template_data: Optional[Dict] = None) -> bool:
    """
    Send email using email service provider
    In production, integrate with SendGrid, AWS SES, or similar
    """
    try:
        # Mock implementation - in production use actual email service
        print(f"Email sent to {to}")
        print(f"Subject: {subject}")
        print(f"Body: {body}")
        
        # Actual implementation would be:
        # import sendgrid
        # from sendgrid.helpers.mail import Mail
        # 
        # message = Mail(
        #     from_email='noreply@swasthaai.com',
        #     to_emails=to,
        #     subject=subject,
        #     plain_text_content=body
        # )
        # sg = sendgrid.SendGridAPIClient(os.environ.get('SENDGRID_API_KEY'))
        # response = sg.send(message)
        
        return True
    except Exception as e:
        print(f"Failed to send email: {str(e)}")
        return False

def send_template_email(to: str, template: str, template_data: Dict) -> bool:
    """
    Send templated email
    """
    # Mock implementation
    print(f"Template email sent to {to} using template {template}")
    return True
