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

    def calculate_reading_time(self, pages_per_hour=30):
        """Расчёт времени чтения книги в часах."""
        if pages_per_hour <= 0:
            raise ValueError("Скорость чтения должна быть больше нуля.")
        return self.__pages / pages_per_hour

    def calculate_reading_days(self, hours_per_day=1):
        """Расчёт количества дней чтения."""
        if hours_per_day <= 0:
            raise ValueError("Количество часов должно быть больше нуля.")
        return self.calculate_reading_time() / hours_per_day

    def display_info(self):
        """Вывод информации о книге."""
        print(f"\nНазвание: {self.title}")
        print(f"Автор: {self._author}")
        print(f"Год издания: {self.__year}")
        print(f"Количество страниц: {self.__pages}")
        print(f"Время чтения: {self.calculate_reading_time():.1f} ч.")


if __name__ == "__main__":
    book1 = Book("Мастер и Маргарита", "Михаил Булгаков", 1967, 480)
    book2 = Book("Преступление и наказание", "Фёдор Достоевский", 1866, 672)
    book3 = Book("Евгений Онегин", "Александр Пушкин", 1833, 224)

    print("=== ИНФОРМАЦИЯ О КНИГАХ ===")
    book1.display_info()
    book2.display_info()
    book3.display_info()

    books = [book1, book2, book3]
    fastest_book = min(books, key=lambda book: book.calculate_reading_time())

    print("\n=== ИТОГОВАЯ ЗАДАЧА ===")
    print(f"Быстрее всего можно прочитать книгу "
          f"\"{fastest_book.title}\".")
    print(f"Время чтения: {fastest_book.calculate_reading_time():.1f} ч.")

    print("\n=== ПРОВЕРКА ИНВАРИАНТОВ ===")
    try:
        Book("Ошибка", "Автор", 900, 100)
    except ValueError as error:
        print(f"Ошибка: {error}")

    try:
        book1.pages = 0
    except ValueError as error:
        print(f"Ошибка: {error}")
