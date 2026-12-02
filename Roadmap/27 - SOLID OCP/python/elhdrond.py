from abc import ABC, abstractmethod

"""
SOLID - OCP
"""


class Form_incorrect:
    def draw_circle(self):
        print("Draw a circle")

    def draw_square(self):
        print("Draw a square")

    def draw_triangle(self):
        print("Draw a triangle")


class Form_correct(ABC):
    @abstractmethod
    def draw_form(self):
        pass


class Square(Form_correct):
    def draw_form(self):
        print("Draw a Square")


class Triangle(Form_correct):
    def draw_form(self):
        print("Draw a Triangle")


class Circle(Form_correct):
    def draw_form(self):
        print("Draw a Circle")


"""
EXTRA EXERCISE
"""


class Operation(ABC):
    @abstractmethod
    def execute(self, num1, num2):
        pass


class Addition(Operation):
    def execute(self, num1, num2):
        return num1 + num2


class Subtraction(Operation):
    def execute(self, num1, num2):
        return num1 - num2


class Multiplication(Operation):
    def execute(self, num1, num2):
        return num1 * num2


class Division(Operation):
    def execute(self, num1, num2):
        return num1 / num2


class Power(Operation):
    def execute(self, a, b):
        return a**b


class Calculator:
    def __init__(self) -> None:
        self.operations = {}

    def add_operation(self, name, operation):
        self.operations[name] = operation

    def calculate(self, name, a, b):
        if name not in self.operations:
            raise ValueError(f"Operation '{name}' is not supported.")
        return self.operations[name].execute(a, b)


if __name__ == "__main__":
    calculator = Calculator()
    calculator.add_operation("addition", Addition())
    calculator.add_operation("subtraction", Subtraction())
    calculator.add_operation("multiplication", Multiplication())
    calculator.add_operation("division", Division())
    calculator.add_operation("power", Power())

    print(calculator.calculate("addition", 8, 3))
    print(calculator.calculate("subtraction", 15, 6))
    print(calculator.calculate("multiplication", 4, 7))
    print(calculator.calculate("division", 20, 4))
    print(calculator.calculate("power", 2, 8))
