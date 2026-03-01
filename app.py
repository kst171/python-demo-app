def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        raise ValueError("Division by zero")
    return a / b


if __name__ == "__main__":
    print("Python Freestyle Demo")
    print("3 * 4 =", multiply(3, 4))