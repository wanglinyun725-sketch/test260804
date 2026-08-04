"""Print a hello world greeting."""


def greet(name="World"):
    """Return a greeting for the given name."""
    return f"Hello, {name}!"


if __name__ == "__main__":
    print(greet())
