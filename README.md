api.py - Модуль для взаимодействия с API сайтов вакансий.
vacancy.py - Модуль для работы с вакансиями.
file_handler - Модуль для работы с файлами.
utils - Модуль вспомогательных функций.
main.py - Главный модуль программы для работы с вакансиями. Точка входа в программу, обеспечивающая взаимодействие с пользователем через консольный интерфейс.
test_utils - Тесты для модуля утилит.
test_api - Тесты для модуля API.
test_file_handler - Тесты для модуля работы с файлами.
test_vacancy - Тесты для модуля вакансий.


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
SOLID
S - Каждый класс имеет одну ответственность
O - Классы открыты для расширения, закрыты для модификации
L - Подклассы заменяемы базовыми классами
I - Интерфейсы разделены по назначению
D - Зависимость от абстракций, а не от конкретики
ООП принципы
Инкапсуляция - Приватные атрибуты и методы
Наследование - Абстрактные базовые классы
Полиморфизм - Общие интерфейсы для разных реализаций
Особенности реализации
Использование __slots__ для оптимизации памяти
Валидация данных в конструкторах
Магические методы для сравнения объектов
Предотвращение дубликатов при сохранении
Типизация всех методов и функций
📝 Примеры сценариев
Сценарий 1: Поиск Python вакансий с высокой зарплатой
> python main.py
Введите поисковый запрос: Python разработчик
Поиск вакансий по запросу: 'Python разработчик'...
Получено 47 вакансий
Вакансии сохранены в файл vacancies.json

=== Меню ===
1. Показать топ N вакансий по зарплате
> 1
Введите количество вакансий для показа: 5

=== Найдено 5 вакансий ===

1. Senior Python Developer
Компания: Яндекс
Зарплата: 300,000 ₽
Ссылка: https://hh.ru/vacancy/12345
Требования: Опыт от 5 лет, знание Django, PostgreSQL
Сценарий 2: Фильтрация по технологиям
=== Меню ===
2. Фильтровать по ключевым словам
> 2
Введите ключевые слова через запятую: Django, FastAPI, Flask

=== Найдено 12 вакансий ===

1. Python Backend Developer
Компания: Тинькофф
Зарплата: 250,000 ₽
...
Сценарий 3: Фильтрация по зарплате
=== Меню ===
3. Фильтровать по зарплате
> 3
Минимальная зарплата (Enter для пропуска): 100000
Максимальная зарплата (Enter для пропуска): 200000

=== Найдено 8 вакансий ===
...
🐛 Обработка ошибок
Программа обрабатывает следующие ошибки:

Сетевые ошибки - При недоступности API
Некорректный JSON - При повреждении файлов
Неверный ввод - Валидация пользовательского ввода
Отсутствие файлов - Создание новых файлов при необходимости
🔧 Расширение функциональности
Добавление нового источника вакансий
class SuperJobAPI(AbstractAPI):
    def get_vacancies(self, keyword: str, per_page: int = 20):
        # Реализация для SuperJob API
        pass
Добавление нового формата файлов
class XMLFileHandler(AbstractFileHandler):
    def add_vacancy(self, vacancy: Vacancy):
        # Реализация для XML
        pass

