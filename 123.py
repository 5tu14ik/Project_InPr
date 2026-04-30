def create_cinema_hall(rows=5, cols=5):
    return [['О' for _ in range(cols)] for _ in range(rows)]


def show_hall(hall):
    print("\n" + "=" * 40)
    print("      СХЕМА ЗАЛА КИНОТЕАТРА")
    print("=" * 40)

    print("   ", end="")
    for col in range(len(hall[0])):
        print(f" {col + 1:2}", end="")
    print("\n   " + "-" * (len(hall[0]) * 3))

    for i, row in enumerate(hall):
        print(f"{i + 1:2} |", end="")
        for seat in row:
            print(f" {seat} ", end="")
        print()
    print("=" * 40)


def book_seat(hall):
    rows = len(hall)
    cols = len(hall[0])

    try:
        row = int(input(f"Введите номер ряда (1-{rows}): "))
        seat = int(input(f"Введите номер места (1-{cols}): "))

        if row < 1 or row > rows or seat < 1 or seat > cols:
            print(f"Ошибка: Номер ряда должен быть от 1 до {rows}, места от 1 до {cols}")
            return False

        if hall[row - 1][seat - 1] == 'Х':
            print("Ошибка: Это место уже забронировано!")
            return False

        hall[row - 1][seat - 1] = 'Х'
        print(f"Место в ряду {row}, место {seat} успешно забронировано!")
        return True

    except ValueError:
        print("Ошибка: Пожалуйста, введите числа!")
        return False


def cancel_booking(hall):
    rows = len(hall)
    cols = len(hall[0])

    try:
        row = int(input(f"Введите номер ряда (1-{rows}): "))
        seat = int(input(f"Введите номер места (1-{cols}): "))

        if row < 1 or row > rows or seat < 1 or seat > cols:
            print(f"Ошибка: Номер ряда должен быть от 1 до {rows}, места от 1 до {cols}")
            return False

        if hall[row - 1][seat - 1] == 'О':
            print("Ошибка: Это место и так свободно!")
            return False

        hall[row - 1][seat - 1] = 'О'
        print(f"Бронирование места в ряду {row}, место {seat} успешно отменено!")
        return True

    except ValueError:
        print("Ошибка: Пожалуйста, введите числа!")
        return False


def main():
    hall = create_cinema_hall()

    print("=" * 50)
    print("   СИСТЕМА БРОНИРОВАНИЯ МЕСТ В КИНОТЕАТРЕ")
    print("=" * 50)

    while True:
        print("\n" + "-" * 50)
        print("МЕНЮ:")
        print("  1. Показать схему зала")
        print("  2. Забронировать место")
        print("  3. Отменить бронирование")
        print("  4. Выйти из программы")
        print("-" * 50)

        choice = input("Выберите действие (1-4): ")

        if choice == '1':
            show_hall(hall)
        elif choice == '2':
            if book_seat(hall):
                show_hall(hall)
        elif choice == '3':
            if cancel_booking(hall):
                show_hall(hall)
        elif choice == '4':
            print("Спасибо за использование системы бронирования! До свидания!")
            break
        else:
            print("Ошибка: Пожалуйста, выберите действие от 1 до 4")


if __name__ == "__main__":
    main()