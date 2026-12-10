from abc import ABC, abstractmethod

# EJERCICIO sin ISP

class WorkerInterface(ABC):
    
    @abstractmethod
    def work(self):
        pass
    
    @abstractmethod
    def eat(self):
        pass
    
class HumanBad(WorkerInterface):
    
    def work(self):
        print("Personal Trabajando")
    
    def eat(self):
        print("Personal Comiendo")
        

class RobotBad(WorkerInterface):
    
    def work(self):
        print("Robot Trabajando")
        
    def eat(self):
        # Los robots no comen
        pass

human = HumanBad()
human.work()
human.eat()
    
robot = RobotBad()
robot.work()
robot.eat()
    
# EJERCICIO con ISP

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
        print("Personal Trabajando")
    
    def eat(self):
        print("Personal Comiendo")
        

class Robot(WorkInterface):
    
    def work(self):
        print("Robot Trabajando")
        

human = Human()
human.work()
human.eat()
    
robot = Robot()
robot.work()


# EXTRA

class PrinterInterface(ABC):
    
    @abstractmethod
    def print_bw(self, document: str) -> str:
        ...
    
    
class ColorPrinterInterface(ABC):
    
    @abstractmethod
    def print_color(self, document: str) -> str:
        ...
    
        
class ScannerInterface(ABC):
    
    @abstractmethod
    def scan(self, document: str) -> str:
        ...
    
    
class FaxInterface(ABC):
    
    @abstractmethod
    def send_fax(self, document: str) -> str:
        ...
    
    
class BasicPrinter(PrinterInterface):
   def print_bw(self, document: str):
       print(f"Imprimiendo en blanco y negro el documento: {document}")
       

class ColorPrinter(ColorPrinterInterface):
   def print_color(self, document: str):
       print(f"Imprimiendo a color el documento: {document}")    
        

class MultiFunctionPrinter(PrinterInterface, 
                           ColorPrinterInterface, 
                           ScannerInterface, 
                           FaxInterface):
    def print_bw(self, document: str):
        print(f"Imprimiendo en blanco y negro el documento: {document}")
   
    def print_color(self, document: str):
        print(f"Imprimiendo a color el documento: {document}")
   
    def scan(self, document: str) -> str:
        print(f"Escaneando el documento: {document}")
        return f"Documento: {document} escaneado"

    def send_fax(self, document: str):
        print(f"Enviando por fax el documento: {document}")


def test_printer():
    
    printer = BasicPrinter()
    color_printer = ColorPrinter()
    multifunction_printer = MultiFunctionPrinter()
    
    printer.print_bw("doc.pdf")
    color_printer.print_color("doc.pdf")
    multifunction_printer.print_bw("doc.pdf")
    multifunction_printer.print_color("doc.pdf")
    multifunction_printer.scan("doc.pdf")
    multifunction_printer.send_fax("doc.pdf")
    
test_printer()

# COMPROBACIÓN DEL PRINCIPIO ISP

def test_isp():
    basic = BasicPrinter()
    color = ColorPrinter()
    multi = MultiFunctionPrinter()

    # Cada clase expone solo lo suyo
    assert isinstance(basic, PrinterInterface)
    assert not isinstance(basic, ScannerInterface)
    assert not hasattr(basic, "scan")

    assert isinstance(color, ColorPrinterInterface)
    assert not hasattr(color, "print_bw")
    assert not hasattr(color, "send_fax")
    
    # La multifunción cumple todos los contratos
    for interface in (PrinterInterface, ColorPrinterInterface,
                      ScannerInterface, FaxInterface):
        assert isinstance(multi, interface)
        
test_isp()












