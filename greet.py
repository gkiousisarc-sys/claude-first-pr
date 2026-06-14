import sys


def greet(name, message="Hello"):
    return f"{message}, {name}!"


if __name__ == "__main__":
    name = sys.argv[1] if len(sys.argv) > 1 else "World"
    print(greet(name))
