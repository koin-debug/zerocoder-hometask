def find_max(arr):
    """Возвращает максимальный элемент в списке."""
    if not arr:
        return None
    max_val = arr[0]
    for x in arr[1:]:
        if x > max_val:
            max_val = x
    return max_val


def is_palindrome(s):
    """Проверяет, является ли строка палиндромом."""
    s = s.lower().replace(" ", "")
    return s == s[::-1]
