from src.api import HeadHunterAPI
from src.vacancy import Vacancy
from src.file_handler import JSONFileHandler, CSVFileHandler
from src.utils import (
    filter_vacancies_by_keywords,
    filter_vacancies_by_salary,
    get_top_vacancies,
    print_vacancies
)


def user_interaction() -> None:
    """
    Основная функция взаимодействия с пользователем.

    Предоставляет интерфейс для поиска, фильтрации и сохранения вакансий.
    """
    print("=== Программа поиска вакансий HH.ru ===\n")

    # Инициализация компонентов
    api = HeadHunterAPI()
    json_handler = JSONFileHandler()

    try:
        # Получение поискового запроса
        search_query = input("Введите поисковый запрос: ").strip()
        if not search_query:
            print("Поисковый запрос не может быть пустым!")
            return

        print(f"\nПоиск вакансий по запросу: '{search_query}'...")

        # Получение вакансий с API
        hh_vacancies_data = api.get_vacancies(search_query, per_page=50)

        if not hh_vacancies_data:
            print("Вакансии не найдены!")
            return

        # Преобразование в объекты Vacancy
        vacancies = [Vacancy.from_hh_vacancy(data) for data in hh_vacancies_data]
        print(f"Получено {len(vacancies)} вакансий")

        # Сохранение вакансий в файл
        for vacancy in vacancies:
            json_handler.add_vacancy(vacancy)
        print("Вакансии сохранены в файл vacancies.json")

        # Меню выбора действий
        while True:
            print("\n=== Меню ===")
            print("1. Показать топ N вакансий по зарплате")
            print("2. Фильтровать по ключевым словам")
            print("3. Фильтровать по зарплате")
            print("4. Показать все найденные вакансии")
            print("5. Загрузить сохраненные вакансии")
            print("0. Выход")

            choice = input("\nВыберите действие (0-5): ").strip()

            if choice == "1":
                try:
                    n = int(input("Введите количество вакансий для показа: "))
                    top_vacancies = get_top_vacancies(vacancies, n)
                    print_vacancies(top_vacancies)
                except ValueError:
                    print("Введите корректное число!")

            elif choice == "2":
                keywords = input("Введите ключевые слова через запятую: ").split(',')
                keywords = [word.strip() for word in keywords if word.strip()]
                filtered_vacancies = filter_vacancies_by_keywords(vacancies, keywords)
                print_vacancies(filtered_vacancies)

            elif choice == "3":
                try:
                    min_sal = input("Минимальная зарплата (Enter для пропуска): ").strip()
                    min_salary = int(min_sal) if min_sal else 0

                    max_sal = input("Максимальная зарплата (Enter для пропуска): ").strip()
                    max_salary = int(max_sal) if max_sal else None

                    filtered_vacancies = filter_vacancies_by_salary(
                        vacancies, min_salary, max_salary
                    )
                    print_vacancies(filtered_vacancies)
                except ValueError:
                    print("Введите корректные числа!")

            elif choice == "4":
                print_vacancies(vacancies)

            elif choice == "5":
                saved_vacancies = json_handler.get_vacancies()
                print_vacancies(saved_vacancies)

            elif choice == "0":
                print("До свидания!")
                break

            else:
                print("Неверный выбор! Попробуйте снова.")

    except KeyboardInterrupt:
        print("\n\nПрограмма прервана пользователем.")
    except Exception as e:
        print(f"Произошла ошибка: {e}")


if __name__ == "__main__":
    user_interaction()