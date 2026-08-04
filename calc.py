"""Simple arithmetic helpers."""


def divide(a, b):
    """Return a / b.

    Raises:
        ValueError: if ``b`` is zero.
    """
    if b == 0:
        raise ValueError("division by zero")
    return a / b
