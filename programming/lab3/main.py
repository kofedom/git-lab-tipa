a = float(input("Первое число: "))
op = input("Действие (+, -, *, /): ")
b = float(input("Второе число: "))

if op == "+":
    print(a + b)
elif op == "-":
    print(a - b)
elif op == "*":
    print(a * b)
elif op == "/":
    if b == 0:
        print("Деление на ноль невозможно")
    else:
        print(a / b)
else:
    print("Неизвестное действие")
