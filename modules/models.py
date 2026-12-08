import datetime

class Movie:
    """
    Класс, представляющий фильм в каталоге.
    Атрибуты: id, title, year, genre, director, status, rating, note.
    """
    
    # Допустимые статусы (по заданию: watched и planned)
    VALID_STATUSES = ("watched", "planned")
    
    def __init__(self, title: str, year: int, genre: str, director: str, 
                 status: str = "planned", rating: int = None, note: str = "", 
                 movie_id: int = None):
        """
        Инициализация объекта фильма с проверкой входных данных.
        """
        self.id = movie_id 
        self.title = self._validate_title(title)
        self.year = self._validate_year(year)
        self.genre = self._validate_genre(genre)
        self.director = self._validate_director(director)
        self.status = self._validate_status(status)
        
        self.rating = None
        self.note = ""
        
        if rating is not None:
            self.set_rating(rating)
        
        if note:
            self.note = note.strip()


    def _validate_title(self, title: str) -> str:
        if not title or not str(title).strip():
            raise ValueError("Название фильма не может быть пустым.")
        return str(title).strip()

    def _validate_year(self, year) -> int:
        try:
            year_int = int(year)
        except (ValueError, TypeError):
            raise ValueError("Год должен быть числом.")
        
        current_year = datetime.datetime.now().year
        if year_int < 1888 or year_int > current_year + 5:
            # 1888 - год выхода первого фильма в истории
            raise ValueError(f"Год должен быть в диапазоне от 1888 до {current_year + 5}.")
        return year_int

    def _validate_genre(self, genre: str) -> str:
        if not genre or not str(genre).strip():
            raise ValueError("Жанр не может быть пустым.")
        return str(genre).strip().capitalize()

    def _validate_director(self, director: str) -> str:
        if not director or not str(director).strip():
            raise ValueError("Режиссер не может быть пустым.")
        return str(director).strip()

    def _validate_status(self, status: str) -> str:
        status_lower = str(status).strip().lower()
        if status_lower not in self.VALID_STATUSES:
            raise ValueError(f"Недопустимый статус. Разрешены только: {self.VALID_STATUSES}")
        return status_lower



    def set_rating(self, rating):
        """
        Устанавливает оценку. Оценка может быть только от 1 до 10.
        Если фильм не просмотрен, ставим статус 'watched' автоматически.
        """
        if rating is None:
            self.rating = None
            return

        try:
            rating_int = int(rating)
        except (ValueError, TypeError):
            raise ValueError("Оценка должна быть целым числом.")

        if not (1 <= rating_int <= 10):
            raise ValueError("Оценка должна быть от 1 до 10.")
        
        self.rating = rating_int
        
        # Логично, что если поставили оценку, фильм просмотрен
        if self.status != "watched":
            self.status = "watched"

    def set_status(self, status: str):
        """Безопасное изменение статуса."""
        self.status = self._validate_status(status)

    def add_note(self, note: str):
        """Добавление или обновление заметки."""
        self.note = str(note).strip()



    def to_dict(self) -> dict:
        """
        Преобразует объект в словарь.
        ОЧЕНЬ ВАЖНО: этот метод понадобится твоему коллеге (пункт 2)
        для сохранения в базу данных и для работы с JSON.
        """
        return {
            "id": self.id,
            "title": self.title,
            "year": self.year,
            "genre": self.genre,
            "director": self.director,
            "status": self.status,
            "rating": self.rating,
            "note": self.note
        }

    @classmethod
    def from_dict(cls, data: dict):
        """
        Создает объект Movie из словаря (например, при чтении из БД или JSON).
        """
        return cls(
            title=data.get("title"),
            year=data.get("year"),
            genre=data.get("genre"),
            director=data.get("director"),
            status=data.get("status", "planned"),
            rating=data.get("rating"),
            note=data.get("note", ""),
            movie_id=data.get("id")
        )

    def __str__(self):
        """Красивый вывод для консоли (пригодится для пункта 4 - меню)."""
        rating_str = f"Оценка: {self.rating}/10" if self.rating else "Без оценки"
        note_str = f" | Заметка: {self.note}" if self.note else ""
        return (f"[{self.id}] {self.title} ({self.year}) - {self.genre}, реж. {self.director} "
                f"| Статус: {self.status} | {rating_str}{note_str}")