"""
SOLID: Interface Segregation Principle (ISP)
"""

from abc import ABC, abstractmethod

# Without ISP


class WorkerInterface(ABC):
    @abstractmethod
    def work(self):
        pass

    @abstractmethod
    def eat(self):
        pass


class Human(WorkerInterface):
    def work(self):
        print("Working")

    def eat(self):
        print("Eating")


class Robot(WorkerInterface):
    def work(self):
        print("Working")

    def eat(self):
        # Robots do not eat — forced to implement an irrelevant method
        pass


human = Human()
human.work()
human.eat()

robot = Robot()
robot.work()
robot.eat()  # undesired behaviour: does nothing


# With ISP


class WorkInterface(ABC):
    @abstractmethod
    def work(self):
        pass


class EatInterface(ABC):
    @abstractmethod
    def eat(self):
        pass


class Human(WorkInterface, EatInterface):
    def work(self):
        print("Working")

    def eat(self):
        print("Eating")


class Robot(WorkInterface):
    def work(self):
        print("Working")


human = Human()
human.work()
human.eat()

robot = Robot()
robot.work()


# EXTRA EXERCISE

# -- Interfaces --


class PrinterInterface(ABC):
    @abstractmethod
    def print(self, document: str):
        pass


class ColorPrinterInterface(ABC):
    @abstractmethod
    def print_color(self, document: str):
        pass


class ScannerInterface(ABC):
    @abstractmethod
    def scan(self, document: str) -> str:
        pass


class FaxInterface(ABC):
    @abstractmethod
    def send_fax(self, document: str):
        pass


# -- Classes --


class BlackAndWhitePrinter(PrinterInterface):
    def print(self, document: str):
        print(f"Printing '{document}' in black and white.")


class ColorPrinter(ColorPrinterInterface):
    def print_color(self, document: str):
        print(f"Printing '{document}' in colour.")


class MultifunctionPrinter(
    PrinterInterface, ColorPrinterInterface, ScannerInterface, FaxInterface
):
    def print(self, document: str):
        print(f"Printing '{document}' in black and white.")

    def print_color(self, document: str):
        print(f"Printing '{document}' in colour.")

    def scan(self, document: str) -> str:
        print(f"Scanning '{document}'.")
        return f"Scanned: {document}"

    def send_fax(self, document: str):
        print(f"Sending '{document}' by fax.")


# -- Test --


def test_printers():
    bw_printer = BlackAndWhitePrinter()
    color_printer = ColorPrinter()
    mfp = MultifunctionPrinter()

    bw_printer.print("report.pdf")
    color_printer.print_color("photo.jpg")
    mfp.print("report.pdf")
    mfp.print_color("photo.jpg")
    mfp.scan("contract.pdf")
    mfp.send_fax("invoice.pdf")


test_printers()
