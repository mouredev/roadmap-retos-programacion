from abc import ABC, abstractmethod

# EJERCICIO


class Shape:
    def draw(self):
        pass


class Square(Shape):
    def draw(sel):
        print("Dibuja un cuadrado")


class Circle(Shape):
    def draw(sel):
        print("Dibuja un círculo")


class Triangle(Shape):
    def draw(sel):
        print("Dibuja un triángulo")


# EXTRA


class Operation(ABC):
    @abstractmethod
    def execute(self, a, b):
        pass


class Addition(Operation):
    def execute(self, a, b):
        return a + b


class Subtraction(Operation):
    def execute(self, a, b):
        return a - b


class Multiplication(Operation):
    def execute(self, a, b):
        return a * b


class Division(Operation):
    def execute(self, a, b):
        return a / b


class Calculator:
    def __init__(self):
        self.operations = {}

    def add_operation(self, name, operation):
        self.operations[name] = operation

    def calculate(self, name, a, b):
        if name not in self.operations:
            raise ValueError(f"La operación {name} no está soportada")
        return self.operations[name].execute(name, a, b)


calculator = Calculator()

calculator.add_operation("adición", Addition)
calculator.add_operation("sustracción", Subtraction)
calculator.add_operation("multiplicación", Multiplication)
calculator.add_operation("división", Division)

print(calculator.calculate("adición", 10, 5))
print(calculator.calculate("sustracción", 10, 5))
print(calculator.calculate("multiplicación", 10, 5))
print(calculator.calculate("división", 10, 5))


class Power(Operation):
    def execute(self, a, b):
        return a**b


calculator.add_operation("potenciación", Power)
print(calculator.calculate("potenciación", 10, 5))
