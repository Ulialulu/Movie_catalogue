import os
import psycopg2
from dotenv import load_dotenv

load_dotenv()


# 1. ПОДКЛЮЧЕНИЕ К БАЗЕ ДАННЫХ

def get_connection():
    """Создаёт подключение к PostgreSQL."""

    required_variables = [
        "DB_HOST",
        "DB_PORT",
        "DB_NAME",
        "DB_USER",
        "DB_PASSWORD"
    ]

    missing = [
        name for name in required_variables
        if not os.getenv(name)
    ]

    if missing:
        raise RuntimeError(
            f"Не заданы настройки: {', '.join(missing)}"
        )

    try:
        connection = psycopg2.connect(
            host=os.getenv("DB_HOST"),
            port=int(os.getenv("DB_PORT")),
            dbname=os.getenv("DB_NAME"),
            user=os.getenv("DB_USER"),
            password=os.getenv("DB_PASSWORD")
        )
        return connection

    except (psycopg2.Error, ValueError) as error:
        raise ConnectionError(
            "Не удалось подключиться к PostgreSQL."
        ) from error


# 2. ВСПОМОГАТЕЛЬНЫЕ ФУНКЦИИ

def _validate_movie_id(movie_id):
    """Проверяет корректность идентификатора фильма."""

    if (
        isinstance(movie_id, bool)
        or not isinstance(movie_id, int)
        or movie_id <= 0
    ):
        raise ValueError("ID фильма должен быть положительным целым числом.")


def _row_to_movie(row):
    """Преобразует строку из БД в объект Movie."""

    from .models import Movie

    data = {
        "id": row[0],
        "title": row[1],
        "year": row[2],
        "genre": row[3],
        "director": row[4],
        "status": row[5],
        "rating": row[6],
        "note": row[7]
    }

    return Movie.from_dict(data)


# 3. ДОБАВЛЕНИЕ ФИЛЬМА

def add_movie(movie):
    """Добавляет фильм в базу данных."""

    data = movie.to_dict()
    connection = get_connection()

    try:
        with connection:
            with connection.cursor() as cursor:
                cursor.execute(
                    """
                    INSERT INTO public.movies
                    (title, year, genre, director, status, rating, note)
                    VALUES (%s, %s, %s, %s, %s, %s, %s)
                    RETURNING id;
                    """,
                    (
                        data["title"],
                        data["year"],
                        data["genre"],
                        data["director"],
                        data["status"],
                        data["rating"],
                        data["note"]
                    )
                )

                new_id = cursor.fetchone()[0]

        movie.id = new_id
        return movie

    except psycopg2.Error as error:
        raise RuntimeError(
            "Ошибка при добавлении фильма."
        ) from error

    finally:
        connection.close()


# 4. ПРОСМОТР ВСЕХ ФИЛЬМОВ

def get_all_movies():
    """Возвращает список всех фильмов."""

    connection = get_connection()

    try:
        with connection:
            with connection.cursor() as cursor:
                cursor.execute(
                    """
                    SELECT id, title, year, genre,
                           director, status, rating, note
                    FROM public.movies
                    ORDER BY id;
                    """
                )

                rows = cursor.fetchall()

        return [_row_to_movie(row) for row in rows]

    except psycopg2.Error as error:
        raise RuntimeError(
            "Ошибка при получении списка фильмов."
        ) from error

    finally:
        connection.close()


# 5. ПОИСК ФИЛЬМА ПО ID

def get_movie_by_id(movie_id):
    """Находит фильм по идентификатору."""

    _validate_movie_id(movie_id)
    connection = get_connection()

    try:
        with connection:
            with connection.cursor() as cursor:
                cursor.execute(
                    """
                    SELECT id, title, year, genre,
                           director, status, rating, note
                    FROM public.movies
                    WHERE id = %s;
                    """,
                    (movie_id,)
                )

                row = cursor.fetchone()

        if row is None:
            return None

        return _row_to_movie(row)

    except psycopg2.Error as error:
        raise RuntimeError(
            "Ошибка при поиске фильма."
        ) from error

    finally:
        connection.close()


# 6. ИЗМЕНЕНИЕ ФИЛЬМА

def update_movie(movie):
    """Обновляет информацию о фильме."""

    if movie.id is None:
        raise ValueError("У фильма отсутствует ID.")

    _validate_movie_id(movie.id)
    data = movie.to_dict()
    connection = get_connection()

    try:
        with connection:
            with connection.cursor() as cursor:
                cursor.execute(
                    """
                    UPDATE public.movies
                    SET title = %s,
                        year = %s,
                        genre = %s,
                        director = %s,
                        status = %s,
                        rating = %s,
                        note = %s
                    WHERE id = %s
                    RETURNING id;
                    """,
                    (
                        data["title"],
                        data["year"],
                        data["genre"],
                        data["director"],
                        data["status"],
                        data["rating"],
                        data["note"],
                        movie.id
                    )
                )

                updated = cursor.fetchone()

        return updated is not None

    except psycopg2.Error as error:
        raise RuntimeError(
            "Ошибка при изменении фильма."
        ) from error

    finally:
        connection.close()


# 7. УДАЛЕНИЕ ФИЛЬМА

def delete_movie(movie_id):
    """Удаляет фильм по идентификатору."""

    _validate_movie_id(movie_id)
    connection = get_connection()

    try:
        with connection:
            with connection.cursor() as cursor:
                cursor.execute(
                    """
                    DELETE FROM public.movies
                    WHERE id = %s
                    RETURNING id;
                    """,
                    (movie_id,)
                )

                deleted = cursor.fetchone()

        return deleted is not None

    except psycopg2.Error as error:
        raise RuntimeError(
            "Ошибка при удалении фильма."
        ) from error

    finally:
        connection.close()


# 8. ПРОВЕРКА НАЛИЧИЯ ФИЛЬМА

def movie_exists(title, year):
    """Проверяет, существует ли фильм с таким названием и годом."""

    connection = get_connection()

    try:
        with connection:
            with connection.cursor() as cursor:
                cursor.execute(
                    """
                    SELECT EXISTS (
                        SELECT 1
                        FROM public.movies
                        WHERE title = %s AND year = %s
                    );
                    """,
                    (title, year)
                )

                return cursor.fetchone()[0]

    except psycopg2.Error as error:
        raise RuntimeError(
            "Ошибка при проверке наличия фильма."
        ) from error

    finally:
        connection.close()
