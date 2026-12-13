def show_menu():
    """Показывает главное меню программы."""

    print("\n" + "=" * 40)
    print("          КАТАЛОГ ФИЛЬМОВ")
    print("=" * 40)

    print("1. Добавить фильм")
    print("2. Показать все фильмы")
    print("3. Найти фильм")
    print("4. Подборки фильмов")
    print("5. Статистика")
    print("6. Экспорт данных")
    print("7. Импорт данных")
    print("0. Выход")

    print("=" * 45)


def get_menu_choice():
    """Получает выбор пользователя."""

    while True:
        choice = input("Выберите действие: ").strip()

        if choice in ("0", "1", "2", "3", "4", "5", "6", "7"):
            return choice

        print("Ошибка! Выберите пункт от 0 до 7.")


def show_search_menu():
    """Показывает меню поиска фильма."""

    print("\n" + "=" * 45)
    print("                 ПОИСК ФИЛЬМА")
    print("=" * 45)

    print("1. По названию")
    print("2. По жанру")
    print("3. По году")
    print("0. Назад")

    print("=" * 45)


def get_search_choice():
    """Получает способ поиска."""

    while True:
        choice = input("Выберите способ поиска: ").strip()

        if choice in ("0", "1", "2", "3"):
            return choice

        print("Ошибка! Выберите пункт от 0 до 3.")


def show_movie_details(movie):
    """Показывает подробную информацию о фильме."""

    print("\n" + "=" * 45)
    print("               ИНФОРМАЦИЯ О ФИЛЬМЕ")
    print("=" * 45)

    print(f"ID: {movie.id}")
    print(f"Название: {movie.title}")
    print(f"Год: {movie.year}")
    print(f"Жанр: {movie.genre}")
    print(f"Режиссёр: {movie.director}")
    print(f"Статус: {movie.status}")
    print(f"Оценка: {movie.rating if movie.rating is not None else 'Нет оценки'}")
    print(f"Заметка: {movie.note or 'Нет заметки'}")

    print("=" * 45)


def show_movie_actions():
    """Показывает действия с найденным фильмом."""

    print("\nЧто вы хотите сделать?")
    print("1. Изменить информацию")
    print("2. Удалить фильм")
    print("0. Назад")


def get_movie_action_choice():
    """Получает действие с фильмом."""

    while True:
        choice = input("Выберите действие: ").strip()

        if choice in ("0", "1", "2"):
            return choice

        print("Ошибка! Выберите пункт от 0 до 2.")


def confirm_deletion():
    """Запрашивает подтверждение удаления фильма."""

    while True:
        answer = input(
            "Вы действительно хотите удалить фильм? (да/нет): "
        ).strip().lower()

        if answer in ("да", "д"):
            return True

        if answer in ("нет", "н"):
            return False

        print("Введите 'да' или 'нет'.")


def pause():
    """Ожидает нажатия Enter."""

    input("\nНажмите Enter, чтобы продолжить...")

def show_movies(movies):
    """Выводит список фильмов."""

    if not movies:
        print("\nФильмы не найдены.")
        return

    print("\nСПИСОК ФИЛЬМОВ")
    print("-" * 45)

    for movie in movies:
        print(
            f"ID: {movie.id} | {movie.title} "
            f"({movie.year}) | {movie.genre}"
        )