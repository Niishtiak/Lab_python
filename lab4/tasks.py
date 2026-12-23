import math
import string


# Задача 1. Подсчет гласных в строке
def count_vowels(text: str) -> int:
    vowels = set("aeiouAEIOUаеёиоуыэюяАЕЁИОУЫЭЮЯ")
    return sum(1 for ch in text if ch in vowels)


# Задача 2. Поиск пересечения двух списков (без дубликатов, с сохранением порядка)
def find_common_elements(list1: list, list2: list) -> list:
    set2 = set(list2)
    seen = set()
    result = []
    for item in list1:
        if item in set2 and item not in seen:
            seen.add(item)
            result.append(item)
    return result


# Задача 3. Проверка на простое число
def is_prime(n: int) -> bool:
    if n <= 1:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    limit = math.isqrt(n)
    for d in range(3, limit + 1, 2):
        if n % d == 0:
            return False
    return True


# Задача 4. Проверка на панграмму (английский алфавит)
def is_pangram(text: str) -> bool:
    alphabet = set(string.ascii_lowercase)
    letters_in_text = {ch.lower() for ch in text if ch.isalpha()}
    return alphabet.issubset(letters_in_text)


# Задача 5. Группировка элементов по длине
def group_by_length(words: list[str]) -> dict[int, list[str]]:
    groups: dict[int, list[str]] = {}
    for word in words:
        length = len(word)
        groups.setdefault(length, []).append(word)
    return groups


# Задача 6. Сжатие строки
def compress_string(s: str) -> str:
    if not s:
        return ""
    compressed = []
    count = 1
    for i in range(1, len(s)):
        if s[i] == s[i - 1]:
            count += 1
        else:
            compressed.append(f"{s[i - 1]}{count}")
            count = 1
    compressed.append(f"{s[-1]}{count}")
    result = "".join(compressed)
    return result if len(result) < len(s) else s


# Задача 7. Валидация пароля
def is_strong_password(password: str) -> bool:
    if len(password) < 8:
        return False
    has_upper = any(ch.isupper() for ch in password)
    has_lower = any(ch.islower() for ch in password)
    has_digit = any(ch.isdigit() for ch in password)
    special_chars = set("!@#$%^&*()-_=+[]{}|;:',.<>?/`~")
    has_special = any(ch in special_chars for ch in password)
    return has_upper and has_lower and has_digit and has_special


# Задача 8. Выравнивание вложенного списка
def flatten_list(nested: list) -> list:
    result = []
    for item in nested:
        if isinstance(item, list):
            result.extend(flatten_list(item))
        else:
            result.append(item)
    return result


# Задача 9. Подсчет частоты слов с очисткой
def word_frequency(text: str) -> dict[str, int]:
    freq: dict[str, int] = {}
    punct = string.punctuation + "«»—–…"
    for raw_word in text.split():
        word = raw_word.strip(punct).lower()
        if word:
            freq[word] = freq.get(word, 0) + 1
    return freq


# Задача 10. Безопасное деление элементов списка
def divide_elements(numbers: list[float], divisor: float) -> list[float]:
    if divisor == 0:
        raise ValueError("Деление на ноль невозможно.")
    return [num / divisor for num in numbers]