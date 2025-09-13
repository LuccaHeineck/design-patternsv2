from abc import ABC, abstractmethod

# Toda notificação precisa de um send()
class Notification(ABC):
    @abstractmethod
    def send(self, message: str) -> dict:
        pass

class BasicNotification(Notification):
    def send(self, message: str) -> dict:
        return {
            "message": message,
            "channels": ["básico"],
            "cost": 0
        }

class NotificationDecorator(Notification):
    def __init__(self, notification: Notification):
        self._notification = notification

    def send(self, message: str) -> dict:
        return self._notification.send(message)

class EmailDecorator(NotificationDecorator):
    def send(self, message: str) -> dict:
        result = super().send(message)
        result["channels"].append("📧 email")
        result["cost"] += 0.10
        return result

class SMSDecorator(NotificationDecorator):
    def send(self, message: str) -> dict:
        result = super().send(message)
        result["channels"].append("📱 SMS")
        result["cost"] += 0.25
        return result

class PushDecorator(NotificationDecorator):
    def send(self, message: str) -> dict:
        result = super().send(message)
        result["channels"].append("🔔 push")
        result["cost"] += 0.05
        return result

class WhatsAppDecorator(NotificationDecorator):
    def send(self, message: str) -> dict:
        result = super().send(message)
        result["channels"].append("💬 whatsapp")
        result["cost"] += 0.15
        return result
