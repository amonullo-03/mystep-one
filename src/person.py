class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def __str__(self):
        return f"{self.name}, {self.age} лет"

    def is_adult(self):
        return self.age >= 18

    def to_line(self):
        return f"{self.name};{self.age}\n"
