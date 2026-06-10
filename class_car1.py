
class Car:
    def __init__(self, name, color, year):
        self.car_name = name
        self.car_color = color
        self.year = year
        self.doors = 2
        self.seat = 2
        self.wheels = 4


car = Car('Ford', 'black', 1999)
print(car.car_name)
print(car.car_color)
print(car.year)
car2 = Car('bmw', 'blue', 2020)
print(car2.car_name)
print(car2.car_color)
print(car2.year)
