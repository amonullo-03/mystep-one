#learning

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
            continue
        if min_value <= num <= max_value:
            return num
        print(f"Число должно быть от {min_value} до {max_value} (включительно).")

def ask_person():
    name = ask_name("Введите имя")
    age = ask_int("Введите возраст", 1, 120)
    return {"name": name, "age": age}

#save func. people
def save_people(people):
    people_lst = [f"{p['name']};{p['age']}\n" for p in people]
    with open("people.txt", "w", encoding="utf-8") as f:
        f.writelines(people_lst)

# load func. people
def load_people():
    people = []
    try:
        with open("people.txt", "r", encoding="utf-8") as f:
            lines = f.readlines()
    except FileNotFoundError:
        return people
    for line in lines:
        name, age = line.strip().split(";")
        people.append({"name": name, "age": int(age)})
    return people

def print_people(people):
    if not people:
        print("Список пуст")
    else:
        for i, p in enumerate(people, 1):
            print(f"{i}. {p['name']}, {p['age']} лет.")


people = load_people()
print(f"\nВсего людей: {len(people)}\n")
print_people(people)

count_cycle = ask_int("Сколько людей ввести", 1, 5)
for i in range(count_cycle):
    print(f"\nВведите данные пользователя номер {i+1}.")
    people.append(ask_person())

save_people(people)

print("")
print_people(people)

ages = [p['age'] for p in people]
print(f"\nСредний возраст: {sum(ages) / len(ages):.1f}")
oldest = max(people, key=lambda p: p['age'])
print(f"Старший: {oldest['name']}, {oldest['age']} лет")
