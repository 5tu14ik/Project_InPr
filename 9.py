numbers = int(input("Введите число: "))

if numbers > 1:
    for i in range (2, int(numbers**0.5) + 1):
        if numbers % i == 0:
            print(f"{numbers} не является простым числом")
            break
    else:
        print(f"{numbers} является простым числом")
else:
    print(f"{numbers} является простым числом")