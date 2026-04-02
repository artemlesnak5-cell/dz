#1
class Product:
    def __init__(self, name):
        self.name = name
        self.__price = 0

    def set_price(self, price):
        if price > 0:
            self.__price = price
        else:
            print("Ошибка: цена должна быть больше 0")

    def get_price(self):
        return self.__price


if __name__ == "__main__":
    laptop = Product("Ноутбук")
    laptop.set_price(-100)
    laptop.set_price(50000)

    print(f"Цена товара '{laptop.name}': {laptop.get_price()} руб.")
#2
class Patient:
    def __init__(self, name):
        self.__name = name
        self.__temperature = 36.6

    def set_temperature(self, temp):
        if 35.0 <= temp <= 42.0:
            self.__temperature = temp
        else:
            print("Предупреждение: Некорректная температура")

    def get_health_status(self):
        if self.__temperature <= 37.0:
            return "Здоров"
        else:
            return "Болен"

if __name__ == "__main__":
    patient = Patient("Иван")
    patient.set_temperature(36.6)
    print(f"Температура 36.6: {patient.get_health_status()}")
    patient.set_temperature(38.5)
    print(f"Температура 38.5: {patient.get_health_status()}")
    patient.set_temperature(50.0)
#3
class Rectangle:
    def __init__(self, width, height):
        self._width = width
        self._height = height

    def get_width(self):
        return self._width

    def get_height(self):
        return self._height

    def set_width(self, width):
        if width > 0:
            self._width = width
        else:
            print("Ошибка: ширина должна быть больше 0")

    def set_height(self, height):
        if height > 0:
            self._height = height
        else:
            print("Ошибка: высота должна быть больше 0")

    def get_area(self):
        return self._width * self._height


if __name__ == "__main__":
    rect = Rectangle(10, 20)
    print(f"Площадь: {rect.get_area()}")

    rect.set_width(-5)

    rect.set_width(15)
    print(f"Новая площадь: {rect.get_area()}")
#4
class Employee:
    def __init__(self, name, salary, position):
        self.__name = name
        self.__salary = salary
        self.__position = position

    def get_name(self):
        return self.__name

    def get_salary(self):
        return self.__salary

    def get_position(self):
        return self.__position

    def set_salary(self, salary):
        if 10000 <= salary <= 500000:
            self.__salary = salary
        else:
            print("Ошибка: зарплата должна быть от 10000 до 500000")

    def set_position(self, position):
        if position in ["Junior", "Middle", "Senior"]:
            self.__position = position
        else:
            print("Ошибка: должность может быть только Junior, Middle или Senior")

    def get_tax(self):
        return self.__salary * 0.13


if __name__ == "__main__":
    emp = Employee("Анна", 100000, "Junior")

    emp.set_salary(5000)

    emp.set_position("Intern")

    emp.set_position("Senior")
    print(f"Налог: {emp.get_tax()} руб.")
#5
class Circle:
    def __init__(self, radius):
        self.__radius = radius

    def get_radius(self):
        return self.__radius

    def set_radius(self, radius):
        if radius > 0:
            self.__radius = radius
        else:
            print("Ошибка: радиус должен быть больше 0")

    def get_diameter(self):
        return self.__radius * 2

    def get_area(self):
        return 3.14 * self.__radius * self.__radius

    def get_circumference(self):
        return 2 * 3.14 * self.__radius


if __name__ == "__main__":
    circle = Circle(5)
    print(f"Диаметр: {circle.get_diameter()}")
    print(f"Площадь: {circle.get_area()}")
    print(f"Длина окружности: {circle.get_circumference()}")

    circle.set_radius(10)
    print(f"\nПосле изменения радиуса на 10:")
    print(f"Диаметр: {circle.get_diameter()}")
    print(f"Площадь: {circle.get_area()}")
    print(f"Длина окружности: {circle.get_circumference()}")