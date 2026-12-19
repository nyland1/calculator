"""Консольный калькулятор для двух чисел."""
from math import isfinite


def read_number(text):
    try:
        value = float(text.strip().replace(",", "."))
    except ValueError:
        raise ValueError("Введите число.") from None
    if not isfinite(value):
        raise ValueError("Введите конечное число.")
    return value


def calculate(a, op, b):
    if op == "+":
        result = a + b
    elif op == "-":
        result = a - b
    elif op in ("*", "×"):
        result = a * b
    elif op == "/":
        if b == 0:
            raise ValueError("Делить на ноль нельзя.")
        result = a / b
    else:
        raise ValueError("Выберите +, -, * или /.")
    if not isfinite(result):
        raise ValueError("Слишком большой результат.")
    return result


def main():
    print("Калькулятор. Для выхода вместо первого числа введите q.")
    while True:
        first = input("Первое число: ").strip()
        if first.lower() == "q":
            return
        try:
            a = read_number(first)
            op = input("Операция (+, -, *, /): ").strip()
            b = read_number(input("Второе число: "))
            result = calculate(a, op, b)
        except ValueError as error:
            print("Ошибка:", str(error))
            continue
        print(f"{a:.12g} {op} {b:.12g} = {result:.12g}")


if __name__ == "__main__":
    main()
