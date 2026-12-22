class Book:
    """Класс книги для расчёта времени чтения."""

    def __init__(self, title, author, year, pages):
        self.title = title
        self._author = author
        self.__year = 1000
        self.__pages = 1
        self.year = year
        self.pages = pages

    @property
    def year(self):
        return self.__year

    @year.setter
    def year(self, value):
        if value < 1000 or value > 2026:
            raise ValueError("Год должен быть от 1000 до 2026.")
        self.__year = value

    @property
    def pages(self):
        return self.__pages

    @pages.setter
    def pages(self, value):
        if value <= 0:
            raise ValueError("Количество страниц должно быть больше нуля.")
        self.__pages = value
