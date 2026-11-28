def ask_name(prompt):
    while True:
        name = input(f"{prompt}: ").strip()
        if name.replace(" ", "").replace("-", "").isalpha():
            return name.title()
        else:
            print("Имя не может быть пустым и может содержать только буквы, пробел и дефис, попробуйте снова")

def ask_int(prompt, min_value, max_value):
    while True:
        prompt_num = input(f"{prompt}: ").strip()
        try:
            num = int(prompt_num)
        except ValueError:
            print("Нужно ввести целое число, попробуйте снова")
        if min_value <= num <= max_value:
            return num
        print(f"Число должно быть от {min_value} до {max_value} (включительно).")

            
names =[]
ages = []

count_cycle = ask_int("Сколько людей ввести", 1, 5)

for i in range(count_cycle):
    print(f"Введите данные пользователя номер {i+1}.")
    name = ask_name("Введите имя")
    names.append(name)
    age = ask_int("Введите возраст", 1, 120)
    ages.append(age)

print(f"\nВсего людей {len(names)}")

for i in range(len(names)):
    print(f"{i+1}. {names[i]}, {ages[i]} лет.")

print(f"\nСредний возраст в группе: {sum(ages) / len(ages):.1f}")
