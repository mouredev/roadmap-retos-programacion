"""
SOLID - LSP
"""


# Incorrect
class Bird_Incorrect:
    def fly(self):
        return "Flying"


class Chicken_Incorrect(Bird_Incorrect):
    def fly(self):
        raise Exception("Chickens cannot fly.")


"""
bird = Bird()
bird.fly()
chicken = Chicken()
chicken.fly()
"""


# Correct


class Bird:
    def move(self):
        return "Moving"


class Chicken(Bird):
    def move(self):
        return "Walking"


bird = Bird()
print(bird.move())
chicken = Chicken()
print(chicken.move())

bird = Chicken()
print(bird.move())
chicken = Bird()
print(chicken.move())


"""
    EXTRA EXERCISE
"""


class Vehicle:
    def __init__(self, speed=0):
        self.speed = speed

    def accelerate(self, increment):
        self.speed += increment
        print(f"Speed: {self.speed} mph")

    def brake(self, decrement):
        self.speed -= decrement
        if self.speed <= 0:
            self.speed = 0
        print(f"Speed: {self.speed} mph")


class Car(Vehicle):
    def accelerate(self, increment):
        print("The car is accelerating")
        super().accelerate(increment)

    def brake(self, decrement):
        print("The car is braking")
        super().brake(decrement)


class Bicycle(Vehicle):
    def accelerate(self, increment):
        print("The bicycle is accelerating")
        super().accelerate(increment)

    def brake(self, decrement):
        print("The bicycle is braking")
        super().brake(decrement)


class Motorcycle(Vehicle):
    def accelerate(self, increment):
        print("The motorcycle is accelerating")
        super().accelerate(increment)

    def brake(self, decrement):
        print("The motorcycle is braking")
        super().brake(decrement)


def test_vehicle(vehicle):
    vehicle.accelerate(2)
    vehicle.brake(1)


car = Car()
bicycle = Bicycle()
motorcycle = Motorcycle()

test_vehicle(car)
test_vehicle(bicycle)
test_vehicle(motorcycle)
