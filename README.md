# Каталог фильмов и система личных оценок
Консольное приложение на Python для создания личной коллекции фильмов.

## Команда и роли
| Участник | Роль | Ветка | Основные функции  
|----------|------|-------|------------------ 
| Смолякова Ульяна | Тимлид, тестировщик | main, feature/ui | Архитектура, интеграция, мерж, README
|Шубина Анна | разработчик | feature/database | База данных, соединение с ней
|Лаптева Варвара | разработчик | feature/service | Поиск, подборки, статистика
|Аллаярова Амиля | разработчик, тестировщик | file_manager | работа с json файлами
|Степанова Мария | разработчик | feature/models | класс Movie и работа с ним

## Как запустить проект
1. Склонируйте репозиторий: git clone <url> 
2. Создайте виртуальное окружение: python -m venv .venv 
3. Активируйте: source .venv/bin/activate (Linux/macOS) или venv\Scripts\activate (Windows) 
4. Установите зависимости: pip install -r requirements.txt 
5. Установите и запустите PostgreSQL.
6. Создайте базу данных с названием movie_catalog.
7. В корневой папке проекта создайте файл .env и укажите параметры подключения:
```text
DB_HOST=localhost
DB_PORT=5432
DB_NAME=movie_catalog
DB_USER=postgres
DB_PASSWORD=ваш_пароль
```
8. Выполните SQL-команды из файла schema.sql в Query Tool программы pgAdmin 4. 
9. Запустите: python main.py 

## Технологии и модули 
- Python 3.10+ 

## Структура репозитория 
```text
Movie_catalogue/
│
├── main.py
├── README.md
├── requirements.txt
├── .gitignore
├── schema.sql
│
├── modules/
│   ├── __init__.py
│   ├── models.py
│   ├── database.py
│   ├── file_manager.py
│   ├── service.py
│   └── menu_ui.py
│
├── data/
│   └── movies.json
│
└── reports/
```