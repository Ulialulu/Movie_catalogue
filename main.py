import datetime
from modules import database, menu_ui
from modules.models import Movie
from modules.service import MovieService

service = MovieService(database)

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
                    f"Ошибка! Год должен
                    
