# 📋 Поиск вакансий на HeadHunter

Программа для поиска, фильтрации и сохранения вакансий с платформы hh.ru с удобным консольным интерфейсом.

## 🚀 Возможности

- 🔍 **Поиск вакансий** по ключевым словам через API HeadHunter
- 💾 **Сохранение вакансий** в JSON и CSV форматах
- 🔧 **Фильтрация** по ключевым словам и диапазону зарплат
- 📊 **Сортировка** по уровню зарплаты
- 🏆 **Топ N** лучших вакансий по зарплате
- 🚫 **Предотвращение дубликатов** при сохранении
- 📱 **Интуитивный консольный интерфейс**

## 🛠 Установка

### Требования
- Python 3.8+
- pip

### Установка зависимостей

```bash
# Клонируйте репозиторий
git clone https://github.com/your-username/hh-vacancy-search.git
cd hh-vacancy-search

# Создайте виртуальное окружение
python -m venv venv

# Активируйте виртуальное окружение
# Windows:
venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate

# Установите зависимости
pip install -r requirements.txt
🏃‍♂️ Запуск программы
python main.py
📖 Использование
Основной интерфейс
После запуска программы:

Введите поисковый запрос (например: "Python разработчик")
Выберите действие из меню:
Показать топ N вакансий по зарплате
Фильтровать по ключевым словам
Фильтровать по зарплате
Показать все найденные вакансии
Загрузить сохраненные вакансии
Примеры использования
from src.api import HeadHunterAPI
from src.vacancy import Vacancy
from src.file_handler import JSONFileHandler
from src.utils import get_top_vacancies

# Создание экземпляра API
api = HeadHunterAPI()

# Поиск вакансий
vacancies_data = api.get_vacancies("Python разработчик")

# Преобразование в объекты вакансий
vacancies = [Vacancy.from_hh_vacancy(data) for data in vacancies_data]

# Получение топ-5 вакансий по зарплате
top_vacancies = get_top_vacancies(vacancies, 5)

# Сохранение в файл
file_handler = JSONFileHandler("my_vacancies.json")
for vacancy in top_vacancies:
    file_handler.add_vacancy(vacancy)
🏗 Архитектура проекта
coursework_2/
├── src/                    # Исходный код
│   ├── __init__.py
│   ├── api.py             # Работа с API HeadHunter
│   ├── vacancy.py         # Класс вакансии
│   ├── file_handler.py    # Сохранение в файлы
│   └── utils.py           # Вспомогательные функции
├── tests/                 # Тесты
│   ├── test_api.py
│   ├── test_vacancy.py
│   ├── test_file_handler.py
│   └── test_utils.py
├── main.py               # Точка входа
├── requirements.txt      # Зависимости
├── .gitignore           # Игнорируемые файлы
└── README.md            # Документация
🧩 Модули
api.py - Работа с API
AbstractAPI - Абстрактный класс для API
HeadHunterAPI - Реализация для hh.ru
vacancy.py - Модель вакансии
Vacancy - Класс вакансии с валидацией и сравнением
Поддержка операций сравнения по зарплате
Методы преобразования в/из словаря
file_handler.py - Работа с файлами
AbstractFileHandler - Абстрактный класс для файлов
JSONFileHandler - Сохранение в JSON
CSVFileHandler - Сохранение в CSV
utils.py - Утилиты
Фильтрация по ключевым словам
Фильтрация по зарплате
Сортировка и получение топа
Красивый вывод вакансий
🔧 Основные классы
Класс Vacancy
vacancy = Vacancy(
    title="Python Developer",
    link="https://hh.ru/vacancy/123",
    salary=100000,
    requirement="Знание Python, Django",
    employer="Tech Company"
)

# Сравнение вакансий по зарплате
vacancy1 < vacancy2  # True если зарплата меньше
vacancy1 == vacancy2  # True если одинаковая ссылка

# Преобразования
vacancy_dict = vacancy.to_dict()
vacancy_from_dict = Vacancy.from_dict(vacancy_dict)
API HeadHunter
api = HeadHunterAPI()
vacancies = api.get_vacancies("Python", per_page=50)
Сохранение в файлы
# JSON
json_handler = JSONFileHandler("vacancies.json")
json_handler.add_vacancy(vacancy)
saved_vacancies = json_handler.get_vacancies()

# CSV
csv_handler = CSVFileHandler("vacancies.csv")
csv_handler.add_vacancy(vacancy)
🧪 Тестирование
Запуск тестов
# Все тесты
pytest

# С покрытием кода
pytest --cov=src --cov-report=html

# Конкретный модуль
pytest tests/test_vacancy.py

# Подробный вывод
pytest -v
Структура тестов
test_api.py - Тесты API и подключения
test_vacancy.py - Тесты модели вакансии
test_file_handler.py - Тесты сохранения файлов
test_utils.py - Тесты вспомогательных функций
Покрытие кода: >90%

⚙️ Конфигурация
Настройки API
Программа использует публичное API HeadHunter без авторизации:

Базовый URL: https://api.hh.ru/vacancies
Максимум вакансий за запрос: 100
Область поиска: Россия (area=113)
Форматы файлов
JSON (по умолчанию)
[
  {
    "title": "Python Developer",
    "link": "https://hh.ru/vacancy/123",
    "salary": 100000,
    "requirement": "Знание Python",
    "employer": "Tech Company"
  }
]
CSV
title,link,salary,requirement,employer
Python Developer,https://hh.ru/vacancy/123,100000,Знание Python,Tech Company
🔍 Функции фильтрации
По ключевым словам
filtered = filter_vacancies_by_keywords(vacancies, ["Python", "Django"])
По зарплате
# Минимальная зарплата
filtered = filter_vacancies_by_salary(vacancies, min_salary=80000)

# Диапазон зарплат  
filtered = filter_vacancies_by_salary(vacancies, min_salary=50000, max_salary=120000)
Топ вакансий
top_10 = get_top_vacancies(vacancies, 10)
🎯 Принципы разработки


