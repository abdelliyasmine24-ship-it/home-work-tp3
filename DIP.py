# DIP - Dependency Inversion Principle
from abc import ABC, abstractmethod

class NotificationService(ABC):
    @abstractmethod
    def send(self, message):
        pass


class EmailService(NotificationService):
    def send(self, message):
        print('Sending Email:', message)


class SMSService(NotificationService):
    def send(self, message):
        print('Sending SMS:', message)


class PushService(NotificationService):
    def send(self, message):
        print('Sending Push Notification:', message)


class Notification:
    def __init__(self, service: NotificationService):
        self.service = service

    def send(self, message):
        self.service.send(message)


if __name__ == '__main__':
    Notification(EmailService()).send('Hello Email')
    Notification(SMSService()).send('Hello SMS')
    Notification(PushService()).send('Hello Push')

