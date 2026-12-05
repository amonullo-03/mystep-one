import pytest

from main import load_people, save_people, validate_int, validate_name
from person import Person


# test validate name
@pytest.mark.parametrize("raw,expected", [
    ("Анна", "Анна"), 
    ("анна", "Анна"),
    (" Анна ", "Анна"),
    ("Ли", "Ли"),
    ("ли", "Ли"),
    ("Ан", "Ан"),
    ("А-А", "А-А"),
    ("Ян Ли" , "Ян Ли"),
    ("ян ли" , "Ян Ли"),
    ("а" * 50, f"А{'а' * 49}"),
    ('а а', "А А"),
    ('а' * 25 + " " + 'Б' + 'б' * 24, 'А' + 'а' * 24 + ' ' + 'Б' + 'б' * 24),
    ("Анна-Мария", "Анна-Мария"),
    ("анна-мария", "Анна-Мария")
    ])
def test_validate_name(raw, expected):
    assert validate_name(raw) == expected

@pytest.mark.parametrize( "value", [
    "",
    " ",
    "Ф",
    "Ф" * 51,
    "-А",
    "А-",
    " -А",
    "А- ",
    "-Ан",
    "Ан-",
    " -Ан",
    "Ан- ",
    "-анна-мария",
    "анна-мария-",
    " -анна-мария",
    "анна-мария- ",
    "-анна--мария",
    "анна--мария-",
    " -анна--мария",
    "анна--мария- ",
    "Анна--Мария",
    "Анна -Мария",
    "Анна- Мария",
    "Анна - Мария",
    " Анна - Мария ",
    "Анна - Мария- - ",
    " - -Анна - Мария",
    "--Анна--Мария--",
    " - -Анна - Мария- - ",
    "1234",
    "Анна1"
])
def test_name_invalid(value):
    with pytest.raises(ValueError):
        validate_name(value)

# test validate int
MIN_INT_VALIDATE = 1
MAX_INT_VALIDATE = 120

@pytest.mark.parametrize("test_val,expected", [(" 5 ", 5), ("25", 25), ("1", 1), ("120", 120)])
def test_int_valid(test_val, expected):
    assert validate_int(test_val, MIN_INT_VALIDATE, MAX_INT_VALIDATE) == expected

@pytest.mark.parametrize("value", ["0", "121", "abc", " ", "", "3.5", "-5"])
def test_int_invalid(value):
    with pytest.raises(ValueError):
        validate_int(value, MIN_INT_VALIDATE, MAX_INT_VALIDATE)

# test save_people / load_people
def test_save_and_load(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    people = [Person("Анна", 25), Person("Ян Ли", 30), Person("Анна-Мария", 27)]
    save_people(people)
    loaded = load_people()
    assert [(p.name, p.age) for p in loaded] == [(p.name, p.age) for p in people]

def test_load_no_file(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    loaded = load_people()
    assert loaded == []