import json
import os
import logging
import random

from modules.models import Movie

# Настройка логирования
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

# Пути к файлам
DEFAULT_JSON_PATH = os.path.join("data", "movies_backup.json")
TEST_DATA_PATH = os.path.join("data", "test_movies.json")


def export_to_json(movies: list, file_path: str = DEFAULT_JSON_PATH):
    """
    Экспортирует список фильмов в JSON-файл.
    
    :param movies: список объектов Movie
    :param file_path: путь к файлу для сохранения
    :raises IOError: если не удалось записать файл
    :raises TypeError: если данные не сериализуемы
    """
    try:
        # Создаём папку data, если её нет
        os.makedirs(os.path.dirname(file_path), exist_ok=True)

        # Преобразуем объекты Movie в словари
        data = [movie.to_dict() for movie in movies]

        with open(file_path, "w", encoding="utf-8") as file:
            json.dump(data, file, ensure_ascii=False, indent=4)

        logging.info(f"Экспортировано {len(data)} фильмов в {file_path}")
        return True

    except IOError as error:
        logging.error(f"Ошибка записи в файл {file_path}: {error}")
        raise
    except TypeError as error:
        logging.error(f"Ошибка сериализации данных: {error}")
        raise


def import_from_json(file_path: str = DEFAULT_JSON_PATH) -> list:
    """
    Импортирует фильмы из JSON-файла.
    
    :param file_path: путь к JSON-файлу
    :return: список объектов Movie
    :raises FileNotFoundError: если файл не найден
    :raises json.JSONDecodeError: если файл повреждён
    """
    try:
        if not os.path.exists(file_path):
            logging.warning(f"Файл {file_path} не найден.")
            return []

        with open(file_path, "r", encoding="utf-8") as file:
            data = json.load(file)

        # Преобразуем словари обратно в объекты Movie
        movies = [Movie.from_dict(item) for item in data]
        logging.info(f"Импортировано {len(movies)} фильмов из {file_path}")
        return movies

    except json.JSONDecodeError as error:
        logging.error(f"Файл {file_path} повреждён: {error}")
        raise
    except IOError as error:
        logging.error(f"Ошибка чтения файла {file_path}: {error}")
        raise


def generate_test_data(count: int = 50, file_path: str = TEST_DATA_PATH):
    """
    Генерирует тестовые данные и сохраняет их в JSON.
    
    :param count: количество фильмов для генерации
    :param file_path: путь для сохранения тестовых данных
    """
    titles = [
        "Начало", "Матрица", "Интерстеллар", "Бойцовский клуб",
        "Криминальное чтиво", "Тёмный рыцарь", "Форрест Гамп",
        "Бегущий по лезвию", "Дюна", "Оппенгеймер",
        "Барби", "Джон Уик", "Довод", "Паразиты", "1917"
    ]

    genres = [
        "Фантастика", "Драма", "Боевик", "Триллер",
        "Комедия", "Ужасы", "Мелодрама", "Детектив"
    ]

    directors = [
        "Кристофер Нолан", "Дэвид Финчер", "Квентин Тарантино",
        "Дени Вильнёв", "Ридли Скотт", "Пон Джун-хо", "Сэм Мендес"
    ]

    statuses = ["watched", "planned"]

    movies = []
    for i in range(1, count + 1):
        movie = Movie(
            movie_id=i,
            title=random.choice(titles) + f" #{i}",
            year=random.randint(1990, 2026),
            genre=random.choice(genres),
            director=random.choice(directors),
            status=random.choice(statuses),
            rating=random.randint(1, 10) if random.random() > 0.2 else None,
            note=f"Тестовая заметка #{i}" if random.random() > 0.5 else ""
        )
        movies.append(movie)

    export_to_json(movies, file_path)
    logging.info(f"Сгенерировано {count} тестовых фильмов в {file_path}")
    return movies
