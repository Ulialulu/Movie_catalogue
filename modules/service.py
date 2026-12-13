"""modules/service.py

Сервисный слой каталога фильмов:
    * поиск по названию / жанру / году;
    * подборки по жанру, оценке, статусу;
    * статистика коллекции;
    * валидация пользовательского ввода.

Работает поверх репозитория (modules/database.py).
Ожидаемый интерфейс репозитория:
    repo.get_all_movies() -> list[Movie]
"""
from __future__ import annotations  

import datetime                   

from typing import Optional

from modules.models import Movie

ALLOWED_STATUSES = ("watched", "planned")
RATING_MIN, RATING_MAX = 1, 10
current_year = datetime.datetime.now().year
YEAR_MIN, YEAR_MAX = 1888,current_year + 5


# ---------------------------------------------------------------------------
# Валидация (используется и в service, и в menu_ui)
# ---------------------------------------------------------------------------
class ValidationError(ValueError):
    """Ошибка пользовательского ввода."""


def validate_status(status: str) -> str:
    if not isinstance(status, str) or not status.strip():
        raise ValidationError("Статус обязателен: 'watched' или 'planned'")
    s = status.strip().lower()
    if s not in ALLOWED_STATUSES:
        raise ValidationError(
            f"Недопустимый статус {status!r}. Разрешено: {ALLOWED_STATUSES}"
        )
    return s


def validate_rating(rating) -> Optional[int]:
    """None/'' -> None. Иначе float 1..10."""
    if rating is None or rating == "":
        return None
    try:
        r = int(rating)
    except (TypeError, ValueError):
        raise ValidationError(f"Оценка должна быть целым числом, получено: {rating!r}")
    if not (RATING_MIN <= r <= RATING_MAX):
        raise ValidationError(
            f"Оценка должна быть в диапазоне {RATING_MIN}..{RATING_MAX}, получено: {r}"
        )
    return r


def validate_year(year) -> int:
    try:
        y = int(year)
    except (TypeError, ValueError):
        raise ValidationError(f"Год должен быть целым числом, получено: {year!r}")
    if not (YEAR_MIN <= y <= YEAR_MAX):
        raise ValidationError(f"Год вне допустимого диапазона: {y}")
    return y


# ---------------------------------------------------------------------------
# Сервис
# ---------------------------------------------------------------------------
class MovieService:
    def __init__(self, repository):
        self._repo = repository

    # --- единая точка доступа к данным (адаптер к чужому database.py) ---
    def _all(self) -> list[Movie]:
        try:
            movies = self._repo.get_all_movies()
        except AttributeError as exc:
            raise RuntimeError(
                "Репозиторий не предоставляет get_all_movies(). "
                "Согласуйте интерфейс с modules/database.py"
            ) from exc
        return list(movies) if movies else []

    # ------------------------------------------------------------------
    # Поиск
    # ------------------------------------------------------------------
    def search(
        self,
        title: Optional[str] = None,
        genre: Optional[str] = None,
        year=None,
    ) -> list[Movie]:
        title_q = (title or "").strip().lower() or None
        genre_q = (genre or "").strip().lower() or None
        year_q = validate_year(year) if year not in (None, "") else None

        result = []
        for m in self._all():
            if title_q and title_q not in (m.title or "").lower():
                continue
            if genre_q and genre_q not in (m.genre or "").lower():
                continue
            if year_q is not None and m.year != year_q:
                continue
            result.append(m)
        return result

    # ------------------------------------------------------------------
    # Подборки
    # ------------------------------------------------------------------
    def by_genre(self, genre: str) -> list[Movie]:
        g = (genre or "").strip().lower()
        if not g:
            raise ValidationError("Жанр не может быть пустым")
        return [m for m in self._all() if (m.genre or "").lower() == g]

    def by_rating(
        self,
        min_rating=None,
        max_rating=None,
    ) -> list[Movie]:
        lo = None if min_rating in (None, "") else validate_rating(min_rating)
        hi = None if max_rating in (None, "") else validate_rating(max_rating)
        if lo is not None and hi is not None and lo > hi:
            raise ValidationError(
                f"min_rating ({lo}) больше max_rating ({hi})"
            )
        out = []
        for m in self._all():
            if m.rating is None:
                continue
            r = int(m.rating)
            if lo is not None and r < lo:
                continue
            if hi is not None and r > hi:
                continue
            out.append(m)
        return out

    def by_status(self, status: str) -> list[Movie]:
        s = validate_status(status)
        return [
            m for m in self._all()
            if (m.status or "").strip().lower() == s
        ]

    # ------------------------------------------------------------------
    # Статистика
    # ------------------------------------------------------------------
    def statistics(self) -> dict:
        movies = self._all()
        total = len(movies)

        rated = [m for m in movies if m.rating is not None]
        avg = (
            round(sum(int(m.rating) for m in rated) / len(rated), 2)
            if rated else None
        )

        by_genre: dict[str, int] = {}
        by_status = {"watched": 0, "planned": 0}
        for m in movies:
            g = (m.genre or "").strip() or "Без жанра"
            by_genre[g] = by_genre.get(g, 0) + 1
            s = (m.status or "").strip().lower()
            if s in by_status:
                by_status[s] += 1

        return {
            "total": total,
            "rated_count": len(rated),
            "average_rating": avg,
            "by_genre": dict(
                sorted(by_genre.items(), key=lambda kv: (-kv[1], kv[0]))
            ),
            "by_status": by_status,
        }

    def format_statistics(self) -> str:
        st = self.statistics()
        avg = st["average_rating"]
        avg_str = f"{avg}" if avg is not None else "нет оценок"
        lines = [
            f"Всего фильмов: {st['total']}",
            f"Оценено: {st['rated_count']} (средняя оценка: {avg_str})",
            f"Просмотрено: {st['by_status']['watched']}, "
            f"Запланировано: {st['by_status']['planned']}",
            "Распределение по жанрам:",
        ]
        if st["by_genre"]:
            for g, n in st["by_genre"].items():
                lines.append(f"  - {g}: {n}")
        else:
            lines.append("  (пусто)")
        return "\n".join(lines)


# ---------------------------------------------------------------------------
# Быстрый самотест: python -m modules.service
# ---------------------------------------------------------------------------
if __name__ == "__main__":
    from dataclasses import dataclass

    @dataclass
    class _M:
        id: int
        title: str
        year: int
        genre: str
        director: str
        status: str
        rating: Optional[int]
        note: str

    class _FakeRepo:
        def get_all_movies(self):
            return [
                _M(1, "Inception", 2010, "Sci-Fi", "Nolan", "watched", 9, ""),
                _M(2, "Interstellar", 2014, "Sci-Fi", "Nolan", "watched", 10, ""),
                _M(3, "Tenet", 2020, "Action", "Nolan", "planned", None, ""),
                _M(4, "Memento", 2000, "Thriller", "Nolan", "watched", 8, ""),
            ]

    svc = MovieService(_FakeRepo())
    print("search 'ten':", [m.title for m in svc.search(title="ten")])
    print("search 2014:", [m.title for m in svc.search(year=2014)])
    print("by_genre scifi:", [m.title for m in svc.by_genre("sci-fi")])
    print("by_rating 9-10:", [m.title for m in svc.by_rating(9, 10)])
    print("by_status planned:", [m.title for m in svc.by_status("planned")])
    print()
    print(svc.format_statistics())