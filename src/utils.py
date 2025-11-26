from typing import List
from .vacancy import Vacancy


def filter_vacancies_by_keywords(
        vacancies: List[Vacancy],
        keywords: List[str]
) -> List[Vacancy]:
    """
    Фильтрация вакансий по ключевым словам в требованиях.

    Args:
        vacancies: Список вакансий
        keywords: Список ключевых слов для поиска

    Returns:
        List[Vacancy]: Отфильтрованный список вакансий
    """
    if not keywords:
        return vacancies

    filtered_vacancies = []
    for vacancy in vacancies:
        requirement_lower = vacancy.requirement.lower()
        title_lower = vacancy.title.lower()

        # Проверяем наличие любого из ключевых слов
        for keyword in keywords:
            if keyword.lower() in requirement_lower or keyword.lower() in title_lower:
                filtered_vacancies.append(vacancy)
                break

    return filtered_vacancies


def filter_vacancies_by_salary(
        vacancies: List[Vacancy],
        min_salary: int = 0,
        max_salary: int = None
) -> List[Vacancy]:
    """
    Фильтрация вакансий по диапазону зарплат.

    Args:
        vacancies: Список вакансий
        min_salary: Минимальная зарплата
        max_salary: Максимальная зарплата

    Returns:
        List[Vacancy]: Отфильтрованный список вакансий
    """
    filtered_vacancies = []

    for vacancy in vacancies:
        if vacancy.salary >= min_salary:
            if max_salary is None or vacancy.salary <= max_salary:
                filtered_vacancies.append(vacancy)

    return filtered_vacancies


def sort_vacancies_by_salary(
        vacancies: List[Vacancy],
        reverse: bool = True
) -> List[Vacancy]:
    """
    Сортировка вакансий по зарплате.

    Args:
        vacancies: Список вакансий
        reverse: True для сортировки по убыванию, False по возрастанию

    Returns:
        List[Vacancy]: Отсортированный список вакансий
    """
    return sorted(vacancies, key=lambda x: x.salary, reverse=reverse)


def get_top_vacancies(vacancies: List[Vacancy], n: int) -> List[Vacancy]:
    """
    Получить топ N вакансий с наибольшей зарплатой.

    Args:
        vacancies: Список вакансий
        n: Количество вакансий для возврата

    Returns:
        List[Vacancy]: Топ N вакансий
    """
    sorted_vacancies = sort_vacancies_by_salary(vacancies, reverse=True)
    return sorted_vacancies[:n]


def print_vacancies(vacancies: List[Vacancy]) -> None:
    """
    Вывод списка вакансий в читаемом формате.

    Args:
        vacancies: Список вакансий для вывода
    """
    if not vacancies:
        print("Вакансии не найдены.")
        return

    print(f"\n=== Найдено {len(vacancies)} вакансий ===\n")
    for i, vacancy in enumerate(vacancies, 1):
        print(f"{i}. {vacancy}")
        print("-" * 50)
