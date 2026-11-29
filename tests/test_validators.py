import pytest

from main import validate_name


def test_validate_name():
    assert validate_name("Анна") == "Анна"
    assert validate_name("Ли") == "Ли"
    assert validate_name("Ян Ли") == "Ян Ли"
    assert validate_name("Ли") == "Ли"
    assert validate_name("А" * 50) == "А" * 50

def test_name_too_short():
    with pytest.raises(ValueError):
        validate_name("Ф")

def test_name_too_long():
    with pytest.raises(ValueError):
        validate_name("Ф" * 51)

def test_name_empty():
    with pytest.raises(ValueError):
        validate_name("")

def test_name_not_isalpha():
    with pytest.raises(ValueError):
        validate_name("Анна1")


def test_name_with_hyphen():
    assert validate_name("Анна-Мария") == "Анна-Мария"
