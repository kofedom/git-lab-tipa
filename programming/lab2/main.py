n = int(input("Введите число от 1 до 10: "))
print("Таблица умножения для числа", n)
for i in range(1, 11):
    print(n, "x", i, "=", n * i)