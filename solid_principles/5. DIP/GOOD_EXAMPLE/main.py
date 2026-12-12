from notification_service import NotificationService
from sms_service import SMSService

# Create instances of the notification channels and use the notification service to send messages
sms_service = SMSService()
ns = NotificationService(sms_service)
ns.notify("Message sent via SMS")
