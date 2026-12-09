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


def fibonacci(n: int) -> int:
    if n <= 0:
        return 0
    if n == 1:
        return 1
    a, b = 0, 1
    for _ in range(2, n + 1):
        a, b = b, a + b
    return b


def max_of_three(a: int, b: int, c: int) -> int:
    if a >= b and a >= c:
        return a
    if b >= a and b >= c:
        return b
    return c

