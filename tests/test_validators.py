import pytest

from main import validate_int, validate_name


# test validate name
def test_validate_name():
    assert validate_name(" Анна ") == "Анна"
    assert validate_name("Анна") == "Анна"
    assert validate_name("Ли") == "Ли"
    assert validate_name("ян ли") == "Ян Ли"
    assert validate_name('а' * 50) == f"А{'а' * 49}"
    assert validate_name('а' + ' ' + 'а') == "А А"
    assert validate_name('а' * 25 + " " + 'Б' + 'б' * 24) == 'А' + 'а' * 24 + ' ' + 'Б' + 'б' * 24

def test_name_too_short():
    with pytest.raises(ValueError):
        validate_name("Ф")

def test_name_with_hyphen():
    assert validate_name("анна-мария") == "Анна-Мария"

def test_name_with_hyphen_start():
    with pytest.raises(ValueError):
        validate_name(" -анна-мария")

def test_name_with_hyphen_end():
    with pytest.raises(ValueError):
        validate_name("анна-мария- ")

def test_name_too_long():
    with pytest.raises(ValueError):
        validate_name("Ф" * 51)

def test_name_empty():
    with pytest.raises(ValueError):
        validate_name("")

def test_name_not_isalpha():
    with pytest.raises(ValueError):
        validate_name("Анна1")

def test_name_hyphen_start_after_strip():
    with pytest.raises(ValueError):
        validate_name(" -Ан")

def test_name_hyphen_end_before_strip():
    with pytest.raises(ValueError):
        validate_name("Ан- ")

def test_name_with_two_hyphen():
    with pytest.raises(ValueError):
        validate_name("Анна--Мария")

def test_name_space_before_hyphen():
    with pytest.raises(ValueError):
        validate_name("Анна -Мария")

def test_name_space_after_hyphen():
    with pytest.raises(ValueError):
        validate_name("Анна- Мария")

# test validate int
MIN_INT_VALIDATE = 1
MAX_INT_VALIDATE = 120

def test_validate_int():
    assert validate_int("25", MIN_INT_VALIDATE, MAX_INT_VALIDATE) == 25

def test_int_scope():
    assert validate_int("1", MIN_INT_VALIDATE, MAX_INT_VALIDATE) == 1
    assert validate_int("120", MIN_INT_VALIDATE, MAX_INT_VALIDATE) == 120

def test_int_min_err():
    with pytest.raises(ValueError):
        validate_int("0", MIN_INT_VALIDATE, MAX_INT_VALIDATE)

def test_int_max_err():
    with pytest.raises(ValueError):
        validate_int("121", MIN_INT_VALIDATE, MAX_INT_VALIDATE)

def test_int_not_isdigit():
    with pytest.raises(ValueError):
        validate_int("abc", MIN_INT_VALIDATE, MAX_INT_VALIDATE)

def test_int_empty():
    with pytest.raises(ValueError):
        validate_int("", MIN_INT_VALIDATE, MAX_INT_VALIDATE)

def test_int_too_float():
    with pytest.raises(ValueError):
        validate_int("3.5", MIN_INT_VALIDATE, MAX_INT_VALIDATE)

def test_int_too_negative():
    with pytest.raises(ValueError):
        validate_int("-5", MIN_INT_VALIDATE, MAX_INT_VALIDATE)
