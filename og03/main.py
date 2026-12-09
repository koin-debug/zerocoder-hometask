def sum(a: int, b: int) -> int:
    return a + b


def multiply(a: int, b: int) -> int:
    return a * b


def is_even(n: int) -> bool:
    return n % 2 == 0


def greet(name: str) -> str:
    return f"Привет, {name}!"


def factorial(n: int) -> int:
    if n <= 1:
        return 1
    return n * factorial(n - 1)

