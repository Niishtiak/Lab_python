import pytest
from tasks import (
    is_pangram,
    group_by_length,
    is_strong_password,
    flatten_list,
    word_frequency,
    divide_elements,
)


# Задача 4. Проверка на панграмму
def test_is_pangram_classic():
    assert is_pangram("The quick brown fox jumps over the lazy dog") is True
    assert is_pangram("Pack my box with five dozen liquor jugs!") is True


def test_is_pangram_missing_letters():
    assert is_pangram("The quick brown fox jumps over the lazy do") is False


def test_is_pangram_empty_and_special():
    assert is_pangram("") is False
    assert is_pangram("12345 !@#$%") is False


# Задача 5. Группировка элементов по длине
def test_group_by_length_different():
    words = ["cat", "apple", "dog", "a", "hi"]
    assert group_by_length(words) == {3: ["cat", "dog"], 5: ["apple"], 1: ["a"], 2: ["hi"]}


def test_group_by_length_same():
    assert group_by_length(["one", "two", "six"]) == {3: ["one", "two", "six"]}


def test_group_by_length_empty_list():
    assert group_by_length([]) == {}


def test_group_by_length_with_empty_strings():
    assert group_by_length(["", "hi", ""]) == {0: ["", ""], 2: ["hi"]}


# Задача 7. Валидация пароля
def test_strong_password_valid():
    assert is_strong_password("Str0ng!Pass") is True


def test_strong_password_too_short():
    assert is_strong_password("Ab1!a") is False


def test_strong_password_no_upper():
    assert is_strong_password("weakpass1!") is False


def test_strong_password_no_lower():
    assert is_strong_password("WEAKPASS1!") is False


def test_strong_password_no_digit():
    assert is_strong_password("NoDigit!Pass") is False


def test_strong_password_no_special():
    assert is_strong_password("NoSpecial1Pass") is False


# Задача 8. Выравнивание вложенного списка
def test_flatten_flat_list():
    assert flatten_list([1, 2, 3]) == [1, 2, 3]


def test_flatten_deeply_nested():
    assert flatten_list([1, [2, [3, 4], 5], 6]) == [1, 2, 3, 4, 5, 6]


def test_flatten_with_empty_sublists():
    assert flatten_list([[], [1, []], [2, [3, []]]]) == [1, 2, 3]


def test_flatten_empty_list():
    assert flatten_list([]) == []


# Задача 9. Подсчет частоты слов с очисткой (с фикстурами)
@pytest.fixture
def sample_text():
    return "Cat, cat! The dog chased the cat."


@pytest.fixture
def empty_text():
    return ""


def test_word_frequency_case_and_punctuation(sample_text):
    assert word_frequency(sample_text) == {
        "cat": 3,
        "the": 2,
        "dog": 1,
        "chased": 1,
    }


def test_word_frequency_empty(empty_text):
    assert word_frequency(empty_text) == {}


# Задача 10. Безопасное деление элементов списка
def test_divide_elements_positive_negative_float():
    assert divide_elements([10, -20, 5.0], 2) == [5.0, -10.0, 2.5]


def test_divide_elements_by_zero_raises():
    with pytest.raises(ValueError, match="нуль|ноль"):
        divide_elements([1, 2, 3], 0)