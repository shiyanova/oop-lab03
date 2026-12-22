# Лабораторная работа №3 — Git и ООП

## Описание

Проект демонстрирует настройку рабочего окружения, работу с Git и инкапсуляцию на примере класса `Book`.

## Вариант 11

- Предметная область: библиотека.
- Класс: `Book`.
- Инварианты: год от 1000 до 2026, количество страниц больше нуля.
- Вычислительная задача: расчёт времени чтения книги.

## Атрибуты

- `title` — название книги, public;
- `_author` — автор, protected;
- `__year` — год издания, private;
- `__pages` — количество страниц, private.

## Методы

- `calculate_reading_time()` — рассчитывает время чтения;
- `calculate_reading_days()` — рассчитывает количество дней чтения;
- `display_info()` — выводит информацию о книге;
- геттеры и сеттеры `year` и `pages` проверяют инварианты.

## Формула

`время чтения = количество страниц / скорость чтения`.

В программе используется скорость 30 страниц в час.

## Запуск

```bash
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python book.py
```

Для Windows активация выполняется командой:

```bash
venv\Scripts\activate
```

## Подключение GitHub

После создания пустого репозитория `oop-lab03` на GitHub выполнить:

```bash
git remote add origin https://github.com/<логин>/oop-lab03.git
git branch -M main
git push -u origin main
```
