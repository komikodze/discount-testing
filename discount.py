def read_positive(prompt):
    while True:
        text = input(prompt).strip()
        try:
            value = float(text)
        except ValueError:
            print("Ошибка: введите число.")
            continue
        if value <= 0:
            print("Ошибка: значение должно быть положительным.")
            continue
        return value

def get_discount(total):
    if total >= 1000:
        return 15
    elif total >= 500:
        return 10
    elif total >= 100:
        return 5
    else:
        return 0

def main():
    price = read_positive("Введите цену: ")
    count = read_positive("Введите количество: ")

    total = price * count
    discount = get_discount(total)
    final = total - total * discount / 100

    print(f"Сумма со скидкой: {final}")

main()