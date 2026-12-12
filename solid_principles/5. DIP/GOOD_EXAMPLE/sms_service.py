from notification_channel import NotificationChannel

class SMSService(NotificationChannel):
    def send(self, message):
        print(f"Sending message by SMS: {message}")