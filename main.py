
from modules import database, menu_ui
from modules.models import Movie
from modules.service import MovieService

service = MovieService(database)


def add_movie():
    """Добавляет новый фильм."""

    print("\nДОБАВЛЕНИЕ ФИЛЬМА")

    title = input("Название: ").strip()
    year = input("Год выпуска: ").strip()
    genre = input("Жанр: ").strip()
    director = input("Режиссёр: ").strip()

    status = input("Статус (watched / planned): ").strip().lower()

    if status not in ("watched", "planned"):
        raise ValueError("Некорректный статус.")

    rating_input = input(
        "Оценка от 1 до 10 (Enter — без оценки): "
    ).strip()

    rating = int(rating_input) if rating_input else None

    note = input("Заметка (можно оставить пустой): ").strip()

    movie = Movie(
        title=title,
        year=year,
        genre=genre,
        director=director,
        status=status,
        rating=rating,
        note=note
    )

    database.add_movie(movie)

    print("\nФильм успешно добавлен!")


def show_all_movies():
    """Показывает все фильмы."""

    movies = database.get_all_movies()

    menu_ui.show_movies(movies)
    menu_ui.pause()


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

            movie_id = input(
                "\nВведите ID фильма для просмотра "
                "(Enter — назад): "
            ).strip()

            if not movie_id:
                continue

            movie = database.get_movie_by_id(int(movie_id))

            if movie is None:
                print("Фильм с таким ID не найден.")
                menu_ui.pause()
                continue

            menu_ui.show_movie_details(movie)

            action = menu_ui.show_movie_actions()

            if action == "1":
                update_movie(movie)

            elif action == "2":
                if menu_ui.confirm_deletion():
                    deleted = database.delete_movie(movie.id)

                    if deleted:
                        print("Фильм успешно удалён.")
                    else:
                        print("Не удалось удалить фильм.")

            menu_ui.pause()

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
                print("\nПодборки фильмов пока подключаются.")
                menu_ui.pause()

            elif choice == "5":
                print(service.format_statistics())
                menu_ui.pause()

            elif choice == "6":
                print("\nЭкспорт данных пока подключается.")
                menu_ui.pause()

            elif choice == "7":
                print("\nИмпорт данных пока подключается.")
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