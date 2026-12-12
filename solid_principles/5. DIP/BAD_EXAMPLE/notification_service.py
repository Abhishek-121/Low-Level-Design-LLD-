from email_service import EmailService
from sms_service import SMSService
# This is a bad example of the Dependency Inversion Principle (DIP) because
# NotificationService is tightly coupled to EmailService and SMSService.
class NotificationService:
    def __init__(self):
        self.email_service = EmailService()
        self.sms_service = SMSService()

    # Tightly Coupled
    def notify_by_email(self, message):
        self.email_service.send_message(message)

    def notify_by_sms(self, message):
        self.sms_service.send_message(message)

notif_service = NotificationService()
notif_service.notify_by_email("Message Sent !!")
notif_service.notify_by_sms("Message Sent !!")
