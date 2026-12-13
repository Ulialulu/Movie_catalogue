
import datetime
from modules import database, menu_ui, file_manager
from modules.models import Movie
from modules.service import MovieService

service = MovieService(database)


def manage_movies_from_list(movies):
    """Позволяет выбирать фильмы из списка и выполнять действия с ними."""

    while True:
        if not movies:
            print("\nСписок фильмов пуст.")
            menu_ui.pause()
            return

        print("\nВЫБОР ФИЛЬМА")
        menu_ui.show_movies(movies)

        movie_id_input = input(
            "\nВведите ID фильма для действий (0 — назад): "
        ).strip()

        if movie_id_input == "0":
            return

        try:
            movie_id = int(movie_id_input)
        except ValueError:
            print("Введите корректный ID — целое число.")
            menu_ui.pause()
            continue

        # Проверяем, что фильм действительно есть в показанном списке.
        if not any(movie.id == movie_id for movie in movies):
            print("Фильма с таким ID в этом списке нет.")
            menu_ui.pause()
            continue

        movie = database.get_movie_by_id(movie_id)

        if movie is None:
            print("Фильм не найден в базе данных.")
            menu_ui.pause()
            continue

        # После изменения остаёмся в меню действий с этим фильмом.
        while True:
            menu_ui.show_movie_details(movie)
            menu_ui.show_movie_actions()

            action = menu_ui.get_movie_action_choice()

            if action == "1":
                update_movie(movie)

                # Получаем обновлённую версию фильма из базы.
                updated_movie = database.get_movie_by_id(movie.id)

                if updated_movie is not None:
                    movie = updated_movie

                    for index, item in enumerate(movies):
                        if item.id == movie.id:
                            movies[index] = movie
                            break

                menu_ui.pause()

            elif action == "2":
                if menu_ui.confirm_deletion():
                    deleted = database.delete_movie(movie.id)

                    if deleted:
                        print("Фильм успешно удалён.")

                        # Убираем удалённый фильм из текущего списка.
                        movies[:] = [
                            item for item in movies
                            if item.id != movie.id
                        ]
                    else:
                        print("Не удалось удалить фильм.")

                    menu_ui.pause()

                # После удаления или отмены возвращаемся к списку.
                break

            elif action == "0":
                # Возвращаемся к выбору фильма из списка.
                break

def show_collections():
    """Показывает подборки фильмов."""

    while True:
        print("\n" + "=" * 40)
        print("       ПОДБОРКИ ФИЛЬМОВ")
        print("=" * 40)

        print("1. По жанру")
        print("2. По оценке")
        print("3. По статусу")
        print("0. Назад")

        choice = input("Выберите подборку: ").strip()

        try:
            if choice == "1":
                genre = input("Введите жанр: ").strip()

                movies = service.by_genre(genre)

            elif choice == "2":
                min_rating = input(
                    "Минимальная оценка (Enter — без ограничения): "
                ).strip()

                max_rating = input(
                    "Максимальная оценка (Enter — без ограничения): "
                ).strip()

                if not min_rating and not max_rating:
                    print("Укажите хотя бы одну границу оценки.")
                    continue

                movies = service.by_rating(
                    min_rating or None,
                    max_rating or None
                )

            elif choice == "3":
                print("\n1. Просмотренные")
                print("2. Запланированные")

                status_choice = input("Выберите статус: ").strip()

                if status_choice == "1":
                    status = "watched"
                elif status_choice == "2":
                    status = "planned"
                else:
                    print("Неверный выбор.")
                    continue

                movies = service.by_status(status)

            elif choice == "0":
                break

            else:
                print("Неверный пункт меню.")
                continue

            print("\nРЕЗУЛЬТАТЫ ПОДБОРКИ")
            print("-" * 40)

            if not movies:
                print("Фильмы не найдены.")
            else:
                for movie in movies:
                    print(
                        f"\n{movie.title} ({movie.year})"
                        f"\nЖанр: {movie.genre}"
                        f"\nРежиссёр: {movie.director}"
                        f"\nСтатус: {movie.status}"
                        f"\nОценка: {movie.rating if movie.rating is not None else 'нет оценки'}"
                    )

                print(f"\nВсего найдено фильмов: {len(movies)}")

            manage_movies_from_list(movies)

        except ValueError as error:
            print(f"\nОшибка: {error}")
            input("Нажмите Enter, чтобы продолжить...")

def get_required_input(prompt, error_message):
    """Повторно запрашивает обязательное текстовое поле."""

    while True:
        value = input(prompt).strip()

        if value:
            return value

        print(error_message)

def add_movie():
    """Добавляет новый фильм с повторной проверкой ввода."""

    print("\nДОБАВЛЕНИЕ ФИЛЬМА")

    title = get_required_input(
        "Название: ",
        "Название не может быть пустым."
    )

    genre = get_required_input(
        "Жанр: ",
        "Жанр не может быть пустым."
    )

    director = get_required_input(
        "Режиссёр: ",
        "Режиссёр не может быть пустым."
    )

    current_year = datetime.datetime.now().year

    while True:
        year = input("Год выпуска: ").strip()

        try:
            year_int = int(year)

            if year_int < 1888 or year_int > current_year + 5:
                print(
                    f"Ошибка! Год должен быть от 1888 "
                    f"до {current_year + 5}."
                )
                continue

            break

        except ValueError:
            print("Ошибка! Введите год целым числом.")

    while True:
        status = input(
            "Статус (watched / planned): "
        ).strip().lower()

        if status in ("watched", "planned"):
            break

        print("Ошибка! Введите watched или planned.")

    while True:
        rating_input = input(
            "Оценка от 1 до 10 (Enter — без оценки): "
        ).strip()

        try:
            rating = int(rating_input) if rating_input else None

            if rating is not None and not 1 <= rating <= 10:
                print("Ошибка! Оценка должна быть от 1 до 10.")
                continue

            break

        except ValueError:
            print("Ошибка! Введите целое число от 1 до 10.")

    note = input("Заметка (можно оставить пустой): ").strip()

    try:
        movie = Movie(
            title=title,
            year=year_int,
            genre=genre,
            director=director,
            status=status,
            rating=rating,
            note=note
        )

        database.add_movie(movie)
        print("\nФильм успешно добавлен!")

    except (ValueError, TypeError) as error:
        print(f"\nОшибка при создании фильма: {error}")


def show_all_movies():
    """Показывает все фильмы и позволяет выполнять с ними действия."""

    movies = database.get_all_movies()
    manage_movies_from_list(movies)


def search_movie():
    """Ищет фильм и позволяет изменить или удалить его."""

    while True:
        menu_ui.show_search_menu()
        search_choice = menu_ui.get_search_choice()

        if search_choice == "0":
            break

        try:
            if search_choice == "1":
                title = input("Введите название: ").strip()
                if not title:
                    print("Название не может быть пустым.")
                    menu_ui.pause()
                    continue

                movies = service.search(title=title)

            elif search_choice == "2":
                genre = input("Введите жанр: ").strip()
                if not genre:
                    print("Жанр не может быть пустым.")
                    menu_ui.pause()
                    continue

                movies = service.search(genre=genre)

            elif search_choice == "3":
                year = input("Введите год: ").strip()
                movies = service.search(year=year)

            menu_ui.show_movies(movies)

            if not movies:
                menu_ui.pause()
                continue

            manage_movies_from_list(movies)

        except (ValueError, TypeError) as error:
            print(f"\nОшибка ввода: {error}")
            menu_ui.pause()

        except Exception as error:
            print(f"\nОшибка при поиске фильма: {error}")
            menu_ui.pause()


def update_movie(movie):
    """Изменяет информацию о фильме."""

    print("\nИЗМЕНЕНИЕ ИНФОРМАЦИИ")
    print("Enter — оставить прежнее значение.")
    print("Для заметки и оценки введите '-' чтобы очистить поле.")

    title = input(f"Название [{movie.title}]: ").strip()
    year = input(f"Год [{movie.year}]: ").strip()
    genre = input(f"Жанр [{movie.genre}]: ").strip()
    director = input(f"Режиссёр [{movie.director}]: ").strip()

    status = input(
        f"Статус [{movie.status}] (watched / planned): "
    ).strip().lower()

    if not status:
        status = movie.status
    elif status not in ("watched", "planned"):
        raise ValueError("Некорректный статус.")

    rating_input = input(
        f"Оценка [{movie.rating if movie.rating is not None else 'нет'}]: "
    ).strip()

    if rating_input == "-":
        rating = None
    elif rating_input:
        rating = int(rating_input)
    else:
        rating = movie.rating

    note_input = input(
        f"Заметка [{movie.note or 'нет'}]: "
    ).strip()

    if note_input == "-":
        note = ""
    elif note_input:
        note = note_input
    else:
        note = movie.note

    updated_movie = Movie(
        title=title or movie.title,
        year=year or movie.year,
        genre=genre or movie.genre,
        director=director or movie.director,
        status=status,
        rating=rating,
        note=note,
        movie_id=movie.id
    )

    updated = database.update_movie(updated_movie)

    if updated:
        print("\nИнформация о фильме успешно обновлена.")
    else:
        print("\nНе удалось обновить фильм.")


def main():
    """Главная функция программы."""

    print("Добро пожаловать в каталог фильмов!")

    while True:
        try:
            menu_ui.show_menu()
            choice = menu_ui.get_menu_choice()

            if choice == "1":
                try:
                    add_movie()
                except (ValueError, TypeError) as error:
                    print(f"\nОшибка ввода: {error}")
                except Exception as error:
                    print(f"\nНе удалось добавить фильм: {error}")

                menu_ui.pause()

            elif choice == "2":
                show_all_movies()

            elif choice == "3":
                search_movie()

            elif choice == "4":
                show_collections()

            elif choice == "5":
                print(service.format_statistics())
                menu_ui.pause()

            elif choice == "6":
                try:
                    movies = database.get_all_movies()
                    if not movies:
                        print("\nКоллекция пуста. Нечего экспортировать.")
                    else:
                        file_manager.export_to_json(movies)
                        print(f"\nЭкспортировано {len(movies)} фильмов в data/movies_backup.json")
                except Exception as error:
                    print(f"\nОшибка при экспорте: {error}")
                menu_ui.pause()

            elif choice == "7":
                try:
                    movies = file_manager.import_from_json()

                    if not movies:
                        print("\nФайл не найден или пуст. Сначала экспортируйте данные.")
                    else:
                        for movie in movies:
                            if database.movie_exists(movie.title, movie.year):
                                   continue

                            database.add_movie(movie)
                        print("\nИмпорт завершён!")

                except Exception as error:
                    print(f"\nОшибка при импорте: {error}")
                menu_ui.pause()


            elif choice == "0":
                print("\nСпасибо за использование каталога!")
                break

        except ConnectionError as error:
            print(f"\nОшибка подключения к базе данных: {error}")
            menu_ui.pause()

        except Exception as error:
            print(f"\nПроизошла ошибка: {error}")
            menu_ui.pause()


if __name__ == "__main__": 
    main() 