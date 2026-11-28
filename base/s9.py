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

def save_people(people):
    people_lst = [f"{p['name']};{p['age']}\n" for p in people]
    with open("people.txt", "w", encoding="utf-8") as f:
        f.writelines(people_lst)

def load_people():
    people = []
    try:
        with open("people.txt", "r", encoding="utf-8") as f:
            lines = f.readlines()
    except FileNotFoundError:
        return people
    for line in lines:
        if not line.strip():
            continue
        name, age = line.strip().split(";")
        people.append({"name": name, "age": int(age)})
    return people

def print_people(people):
    if people:
        for i, p in enumerate(people, 1):
            print(f"{i}. {p['name']}, {p['age']} лет.")
    else:
        print("Нет данных для отображения")

def print_stats(people):
    if people:
        ages = [p['age'] for p in people]
        print(f"Средний возраст: {sum(ages) / len(ages):.1f}")
        oldest = max(people, key=lambda p: p['age'])
        print(f"Старший: {oldest['name']}, {oldest['age']} лет")
    else:
        print("Нет данных для статистики")

def add_one_person(people):
    print(f"Введите данные пользователя номер {len(people)+1}.")
    people.append(ask_person())

def delete_person(people):
    if people:
        print_people(people)
        index = ask_int("Введите номер человека для удаления", 1, len(people))
        print(f"Вы выбрали: {people[index - 1]['name']}, {people[index - 1]['age']} лет.")
        print("Вы уверены, что хотите удалить этого человека?\n1. Да \n2. Нет")
        confirm = ask_int("Введите номер действия", 1, 2)
        if confirm == 1:
            del_user = people.pop(index - 1)
            print(f"Удален: {del_user['name']}, {del_user['age']} лет.")
            return True
        else:
            print("Удаление отменено.")
        return False
    else:
        print("Нет данных для удаления")
        return False

menu_titles = {
    1: "Показать список",
    2: "Добавить человека",
    3: "Удалить человека",
    4: "Статистика (средний и старший)",
    5: "Выход"
}

menu_text = "Меню:\n" + "\n".join(f"{k}. {v}" for k, v in menu_titles.items())
people = load_people()

try:
    while True:
        print("\n" + menu_text)
        choice = ask_int("\nВыберите пункт", 1, len(menu_titles))
        if choice == 1:
            print_people(people)
        elif choice == 2:
            add_one_person(people)
            save_people(people)
        elif choice == 3:
            status_del = delete_person(people)
            if status_del:
                save_people(people)
        elif choice == 4:
            print_stats(people)
        else:
            print("Выход из программы.")
            break
except KeyboardInterrupt:
    print("\nПрограмма завершена пользователем.")