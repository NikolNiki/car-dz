class Car:
    def __init__(self, brand: str, age: int, fuel: float):
        self.brand = brand
        self.age = age
        self.fuel = fuel

    @property
    def condition(self) -> str:
        if self.age < 3:
            return "нове авто"
        elif 3 <= self.age <= 10:
            return "середній стан"
        else:
            return "старе авто"

    @property
    def fuel_status(self) -> str:
        if self.fuel < 15:
            return "Потрібно заправитись"
        else:
            return "Можна їхати далеко"

    def refuel(self, amount: float):
        if amount > 0:
            self.fuel += amount
            print(f"[{self.brand}] Заправлено на {amount} л. Поточний баланс: {self.fuel} л.")
        else:
            print("Кількість пального для заправки має бути більшою за 0.")

        def __str__(self) -> str:
            return f"Автомобіль: {self.brand}, Вік: {self.age} років ({self.condition}), Пальне: {self.fuel} л."

car1 = Car("Toyota", 5, 10.0)
car2 = Car("Audi", 12, 45.5)

print("---Створені об´єкти---")
print(car1)
print(car2)

print("\n--- Системна інформація (id та __dict__) ---")
print(f"ID car1: {id(car1)}")
print(f"ID car2: {id(car2)}")

print(f"__dict__ car1: {car1.__dict__}")
print(f"__dict__ car2: {car2.__dict__}")

print("\n--- Робота з пальним та методами ---")

car1.fuel = 8.0
print(f"Змінено пальне для car1 вручну: {car1.fuel} л.")

car1.refuel(25.0)

print("\n---Перевірка property ---")

print(f"Стан car1: {car1.condition} -> {car1.fuel_status}")
print(f"Стан car2: {car2.condition} -> {car2.fuel_status}")

print("\n--- Порівняння характеристик двох авто ---")

if car1.fuel > car2.fuel:
    print(f"В автомобілі {car1.brand} більше бензину ({car1.fuel} л), ніж в {car2.brand} ({car2.fuel} л).")
elif car1.fuel < car2.fuel:
    print(f"В автомобілі {car2.brand} більше бензину ({car2.fuel} л), ніж в {car1.brand} ({car1.fuel} л).")
else:
    print(f"В обох автомобілях однакова кількість бензину ({car1.fuel} л).")
