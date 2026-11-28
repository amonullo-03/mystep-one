while True:
    name = input("Введите своё имя: ").strip()
    if name.isalpha():
        break
    print("Имя не может быть пустым и может содержать только буквы, попробуйте снова")

while True:
    try:
        age = int(input("Введите свой возраст: "))
        if 1 <= age <= 120:
            break
        print("Возраст должен быть от 1 до 120 (включительно).")
    except ValueError:
        print("Нужно ввести целое число, попробуйте снова.")

print(f"Привет, {name.title()}! Через 10 лет вам будет {age + 10}.")
