"""Simple arithmetic helpers."""


def divide(a, b):
    """Return a / b, raising ValueError instead of ZeroDivisionError for b == 0."""
    if b == 0:
        raise ValueError("division by zero")
    return a / b
