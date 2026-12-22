class Book:
    """Класс книги для расчёта времени чтения."""

    def __init__(self, title, author, year, pages):
        self.title = title
        self._author = author
        self.__year = year
        self.__pages = pages
