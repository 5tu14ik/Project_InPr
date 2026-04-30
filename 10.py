import random


def hangman():
    words = [
        "программа", "компьютер", "алгоритм", "интерфейс", "программист",
        "видеокарта", "процессор", "клавиатура", "интернет", "браузер",
        "смартфон", "телефон", "телеграмма", "вертолет", "самолет",
        "автомобиль", "трактор", "велосипед", "мотоцикл", "поезд",
        "крокодил", "бегемот", "жираф", "кенгуру", "попугай",
        "дельфин", "медведь", "лисица", "заяц", "волк",
        "помидор", "огурец", "картофель", "морковь", "капуста",
        "яблоко", "груша", "апельсин", "мандарин", "виноград",
        "Москва", "Петербург", "Владивосток", "Екатеринбург", "Новосибирск",
        "математика", "физика", "химия", "биология", "география"
    ]

    secret_word = random.choice(words).lower()
    guessed_letters = []
    attempts = 6

    print("Добро пожаловать в игру 'Виселица'!")
    print(f"У вас есть {attempts} попыток, чтобы угадать слово.")
    print("Загаданное слово состоит из", len(secret_word), "букв.")

    while attempts > 0:
        display_word = ""
        for letter in secret_word:
            if letter in guessed_letters:
                display_word += letter + " "
            else:
                display_word += "_ "

        print("\nСлово:", display_word)
        print(f"Осталось попыток: {attempts}")
        print(f"Использованные буквы: {', '.join(guessed_letters)}")

        guess = input("Введите букву: ").lower()

        if len(guess) != 1 or not guess.isalpha():
            print("Пожалуйста, введите одну букву!")
            continue

        if guess in guessed_letters:
            print("Вы уже вводили эту букву!")
            continue

        guessed_letters.append(guess)

        if guess in secret_word:
            print(f"Отлично! Буква '{guess}' есть в слове!")
        else:
            print(f"К сожалению, буквы '{guess}' нет в слове.")
            attempts -= 1

        word_guessed = True
        for letter in secret_word:
            if letter not in guessed_letters:
                word_guessed = False
                break

        if word_guessed:
            print(f"\nПоздравляем! Вы угадали слово: {secret_word}")
            print("Вы победили!")
            break

        print_hangman(attempts)

    if attempts == 0:
        print_hangman(attempts)
        print(f"\nИгра окончена! Вы проиграли.")
        print(f"Загаданное слово было: {secret_word}")


def print_hangman(attempts):
    """Функция для отображения виселицы"""
    stages = [
        """
           -----
           |   |
           |   
           |   
           |   
           |   
        -------
        """,
        """
           -----
           |   |
           |   O
           |   
           |   
           |   
        -------
        """,
        """
           -----
           |   |
           |   O
           |   |
           |   
           |   
        -------
        """,
        """
           -----
           |   |
           |   O
           |  /|
           |   
           |   
        -------
        """,
        """
           -----
           |   |
           |   O
           |  /|\\
           |   
           |   
        -------
        """,
        """
           -----
           |   |
           |   O
           |  /|\\
           |  /
           |   
        -------
        """,
        """
           -----
           |   |
           |   O
           |  /|\\
           |  / \\
           |   
        -------
        """
    ]

    print(stages[6 - attempts])


def main():
    while True:
        hangman()
        play_again = input("\nХотите сыграть еще раз? (да/нет): ").lower()
        if play_again != 'да':
            print("Спасибо за игру! До свидания!")
            break


if __name__ == "__main__":
    main()