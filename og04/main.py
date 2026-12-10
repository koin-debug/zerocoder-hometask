def find_max(arr):
    """Возвращает максимальный элемент в списке."""
    if not arr:
        return None
    max_val = arr[0]
    for x in arr[1:]:
        max_val = max(max_val, x)
    return max_val

def is_palindrome(s):
    """Проверяет, является ли строка палиндромом."""
    s = s.lower().replace(" ", "")
    return s == s[::-1]

def count_vowels(s):
    """Возвращает количество гласных букв в строке."""
    vowels = "aeiouAEIOU"
    return sum(1 for c in s if c in vowels)
