class Movie:
    """Класс, представляющий фильм в каталоге."""

    def __init__(
        self,
        title: str,
        year: int,
        genre: str,
        director: str,
        status: str = "planned",
        rating: int = None,
        note: str = "",
        movie_id: int = None
    ):
        self.id = movie_id
        self.title = title
        self.year = year
        self.genre = genre
        self.director = director
        self.status = status
        self.rating = rating
        self.note = note

    def __repr__(self):
        return f"Movie(id={self.id}, title='{self.title}', year={self.year})"

    def to_dict(self):
        """Преобразует объект Movie в словарь для JSON."""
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
        """Создает объект Movie из словаря (из JSON)."""
        return cls(
            movie_id=data.get("id"),
            title=data["title"],
            year=data["year"],
            genre=data["genre"],
            director=data["director"],
            status=data.get("status", "planned"),
            rating=data.get("rating"),
            note=data.get("note", "")
        )
