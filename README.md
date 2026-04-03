# Python SQL Basic Project

Учебный проект на стеке **Python + SQL + NumPy + Matplotlib**.

Этот репозиторий подойдёт для портфолио, практики и как база для ВКР/учебных заданий. Проект показывает, как:
- хранить и запрашивать данные через SQL;
- обрабатывать данные в Python;
- делать базовые вычисления с NumPy;
- строить графики через Matplotlib.

## Стек
- Python 3
- SQLite / базовый SQL
- NumPy
- Matplotlib

## Структура проекта
```bash
python-sql-basic-project/
│── README.md
│── requirements.txt
│── .gitignore
│── src/
│   └── main.py
│── sql/
│   └── schema.sql
│── data/
│   └── students.db
│── plots/
│   └── avg_scores.png
```

## Что делает проект
Проект создаёт базу данных студентов, добавляет тестовые данные, получает данные через SQL-запрос, считает средний балл и строит простой график.

## Установка
```bash
pip install -r requirements.txt
```

## Запуск
```bash
python src/main.py
```

## Что будет после запуска
- создастся база данных SQLite;
- добавятся учебные данные;
- выполнится SQL-запрос;
- рассчитает средний балл;
- сохранит график в папку `plots/`.

## Для GitHub
После создания репозитория можно загрузить проект командами:
```bash
git init
git add .
git commit -m "Initial commit"
git branch -M main
git remote add origin https://github.com/ВАШ_ЛОГИН/python-sql-basic-project.git
git push -u origin main
```

## Идеи для развития
- добавить pandas;
- сделать несколько SQL-запросов;
- добавить фильтрацию по предметам;
- посчитать медиану, минимум и максимум;
- оформить как проект для портфолио.
