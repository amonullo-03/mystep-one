class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def __str__(self):
        return f"{self.name}, {self.age} лет"
    
    def is_adult(self):
        return self.age >= 18

people = [
    Person("Аня", 15),
    Person("Борис", 30),
    Person("Виктор", 14)
]

for p in people:
    print(p)

print()
oldest = max(people, key=lambda p: p.age)
print(f"Старший: {oldest}")

print()
for p in people:
    if p.is_adult():
        print(f"{p} - совершеннолетний")
