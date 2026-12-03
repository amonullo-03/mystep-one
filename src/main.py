from person import Person

MIN_NAME_LEN = 2
MAX_NAME_LEN = 50
FORBIDDEN_CHARACTERS_IN_NAMES = "- ", " -", "--"

def validate_name(name):
    name = name.strip()
    test_name = name.replace(" ", "").replace("-", "")
    if test_name.isalpha():
        if len(test_name) < MIN_NAME_LEN:
            raise ValueError(f"Имя не может быть короче {MIN_NAME_LEN} символов")
        if len(test_name) > MAX_NAME_LEN:
            raise ValueError(f"Имя не может быть длиннее {MAX_NAME_LEN} символов")
        if name.startswith("-") or name.endswith("-"):
            raise ValueError("Имя не может содержать символ дефис(-) по краям")
        for bad_part in FORBIDDEN_CHARACTERS_IN_NAMES:
            if bad_part in name:
                raise ValueError("Дефис не может стоять рядом с пробелом или другим дефисом")
        return name.title()
    raise ValueError("Имя не может быть пустым и может содержать только буквы, пробел и дефис")

def validate_int(num_str, min_value, max_value):
    try:
        num = int(num_str)
    except ValueError:
        raise ValueError("Нужно ввести целое число")
    if min_value <= num <= max_value:
        return num
    raise ValueError(f"Число должно быть от {min_value} до {max_value} (включительно)")

def ask_name(prompt):
    while True:
        name = input(f"{prompt}: ").strip()
        try:
            name = validate_name(name)
            return name
        except ValueError as ve:
            print(f"{ve}, попробуйте снова.")

def ask_int(prompt, min_value, max_value):
    while True:
        prompt_num = input(f"{prompt}: ").strip()
        try:
            return validate_int(prompt_num, min_value, max_value)
        except ValueError as ve:
            print(f"{ve}, попробуйте снова.")

def ask_person():
    name = ask_name("Введите имя")
    age = ask_int("Введите возраст", 1, 120)
    return Person(name=name, age=age)

def print_people(people):
    if people:
        for i, p in enumerate(people, 1):
            print(f"{i}. {p}")
    else:
        print("Нет данных для отображения")

def print_stats(people):
    if people:
        ages = [p.age for p in people]
        print(f"Средний возраст: {sum(ages) / len(ages):.1f}")
        oldest = max(people, key=lambda p: p.age)
        print(f"Старший: {oldest}")
    else:
        print("Нет данных для статистики")

def save_people(people):
    people_lst = [p.to_line() for p in people]
    with open("people.txt", "w", encoding="utf-8") as f:
        f.writelines(people_lst)

def add_one_person(people):
    print(f"Введите данные пользователя номер {len(people)+1}.")
    people.append(ask_person())
    save_people(people)

def confirm(prompt) -> bool:
    print(prompt)
    res = ask_int("Введите номер действия", 1, 2)
    return res == 1

def delete_person(people):
    if people:
        print_people(people)
        index = ask_int("Введите номер человека для удаления", 1, len(people))
        print(f"Вы выбрали: {people[index - 1]}")
        prompt = "Вы уверены, что хотите удалить этого человека?\n1. Да \n2. Нет"
        if confirm(prompt):
            del_user = people.pop(index - 1)
            print(f"Удален: {del_user}")
            save_people(people)
        else:
            print("Удаление отменено.")
    else:
        print("Нет данных для удаления")

def update_person(people):
    if people:
        print_people(people)
        index = ask_int("Введите номер человека для изменения", 1, len(people))
        print(f"Вы выбрали: {people[index - 1]}")
        prompt = "Вы уверены, что хотите изменить данные этого человека?\n1. Да \n2. Нет"
        if confirm(prompt):
            new_person = ask_person()
            people[index - 1] = new_person
            print(f"Изменен: {index}. {new_person}")
            save_people(people)
        else:
            print("Изменение отменено.")
    else:
        print("Нет данных для изменения")

def load_people():
    people = []
    try:
        with open("people.txt", "r", encoding="utf-8") as f:
            lines = f.readlines()
    except FileNotFoundError:
        return people
    for i, line in enumerate(lines, 1):
        cleaned = line.strip()
        if not cleaned:
            continue
        parts = cleaned.split(";")
        try:
            if len(parts) != 2:
                raise ValueError("Неверный формат данных (Ожидалось 2 значения)")
            name, age = parts
            name = validate_name(name.strip())
            age = validate_int(age, 1, 120)
        except ValueError as ve:
            print(f"Строка {i} пропущена: {ve}")
            continue
        people.append(Person(name=name, age=age))
    return people

menu_titles = {
    1: "Показать список",
    2: "Добавить человека",
    3: "Изменить человека",
    4: "Удалить человека",
    5: "Статистика (средний и старший)",
    6: "Выход"
}

menu_functions = {
    1: print_people,
    2: add_one_person,
    3: update_person,
    4: delete_person,
    5: print_stats
}

menu_text = "Меню:\n" + "\n".join(f"{k}. {v}" for k, v in menu_titles.items())

def main():
    people = load_people()
    while True:
        print("\n" + menu_text)
        choice = ask_int("\nВыберите пункт", 1, len(menu_titles))
        if choice in menu_functions:
            menu_functions[choice](people)
        elif choice == len(menu_titles):
            print("Выход из программы.")
            break

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nПрограмма завершена пользователем.")
