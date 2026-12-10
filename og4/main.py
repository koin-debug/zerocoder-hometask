def count_vowels(s):
    """Возвращает количество гласных букв в строке."""
    vowels = "aeiouAEIOU"
    return sum(1 for c in s if c in vowels)
