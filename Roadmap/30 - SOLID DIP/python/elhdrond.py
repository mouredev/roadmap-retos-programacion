"""
SOLID: Dependency Inversion Principle (DIP)
"""

from abc import ABC, abstractmethod

# without DIP


class Switch:
    def turn_on(self):
        print("The lamp is ON")

    def turn_off(self):
        print("The lamp is OFF")


class Lamp:
    def __init__(self) -> None:
        self.switch = Switch()

    def operate(self, command):
        if command == "on":
            self.switch.turn_on()
        elif command == "off":
            self.switch.turn_off()


lamp = Lamp()
lamp.operate("on")
lamp.operate("off")

# with DIP


class AbstractSwitch(ABC):
    @abstractmethod
    def turn_on(self):
        pass

    @abstractmethod
    def turn_off(self):
        pass


class LampSwitch(AbstractSwitch):
    def turn_on(self):
        print("The lamp is ON")

    def turn_off(self):
        print("The lamp is OFF")


class Lamp:
    def __init__(self, switch: AbstractSwitch) -> None:
        self.switch = switch

    def operate(self, command):
        if command == "on":
            self.switch.turn_on()
        elif command == "off":
            self.switch.turn_off()


lamp = Lamp(LampSwitch())
lamp.operate("on")
lamp.operate("off")


# EXTRA EXERCISE

# -- Interface --


class NotificationChannel(ABC):
    @abstractmethod
    def send(self, message: str):
        pass


# -- Implementations --


class EmailNotificationChannel(NotificationChannel):
    def send(self, message: str):
        print(f"[Email] {message}")


class PushNotificationChannel(NotificationChannel):
    def send(self, message: str):
        print(f"[Push] {message}")


class SmsNotificationChannel(NotificationChannel):
    def send(self, message: str):
        print(f"[SMS] {message}")


# -- Service --


class NotificationService:
    def __init__(self, channel: NotificationChannel) -> None:
        self.channel = channel

    def notify(self, message: str):
        self.channel.send(message)


# -- Test --


def test_notifications():
    channels = [
        EmailNotificationChannel(),
        PushNotificationChannel(),
        SmsNotificationChannel(),
    ]
    for channel in channels:
        service = NotificationService(channel)
        service.notify("System alert: maintenance scheduled.")


test_notifications()
