# Каталог фильмов и система личных оценок
Консольное приложение на Python для создания личной коллекции фильмов.

## Команда и роли
| Участник | Роль | Ветка | Основные функции  
|----------|------|-------|------------------ 
| Смолякова Ульяна | Тимлид | main, menu | Архитектура, интеграция, мерж, README
|Шубина Анна | разработчик | database | База данных, соединение с ней
|Лаптева Варвара | разработчик | services | Поиск, подборки, статистика
|Аллаярова Амиля | разработчик, тестировщик | - | -
|Степанова Мария | разработчик | models | класс Movie и работа с ним

## Как запустить проект
1. Склонируйте репозиторий: git clone <url> 
2. Создайте виртуальное окружение: python -m venv .venv 
3. Активируйте: source .venv/bin/activate (Linux/macOS) или venv\Scripts\activate (Windows) 
4. Установите зависимости: pip install -r requirements.txt 
5. Запустите: python main.py 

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