import pytest
from src.utils import (
    filter_vacancies_by_keywords,
    filter_vacancies_by_salary,
    sort_vacancies_by_salary,
    get_top_vacancies,
    print_vacancies,
)
from src.vacancy import Vacancy


class TestUtils:
    """Тесты для функций утилит"""

    @pytest.fixture
    def sample_vacancies(self):
        """Фикстура набора вакансий для тестирования"""
        return [
            Vacancy("Python Developer", "link1", 100000, "Знание Python и Django", "Tech Co"),
            Vacancy("Java Developer", "link2", 80000, "Опыт с Java и Spring", "Java Corp"),
            Vacancy("Python Senior", "link3", 150000, "Senior Python разработчик", "Big Tech"),
            Vacancy("Frontend Developer", "link4", 70000, "React и JavaScript", "Web Studio"),
            Vacancy("Data Scientist", "link5", 0, "Машинное обучение Python", "AI Company"),
        ]

    def test_filter_vacancies_by_keywords_single_match(self, sample_vacancies):
        """Тест фильтрации по одному ключевому слову"""
        result = filter_vacancies_by_keywords(sample_vacancies, ["Python"])

        assert len(result) == 3  # Python Developer, Python Senior, Data Scientist
        titles = [v.title for v in result]
        assert "Python Developer" in titles
        assert "Python Senior" in titles
        assert "Data Scientist" in titles

    def test_filter_vacancies_by_keywords_multiple_keywords(self, sample_vacancies):
        """Тест фильтрации по нескольким ключевым словам"""
        result = filter_vacancies_by_keywords(sample_vacancies, ["Java", "React"])

        assert len(result) == 2  # Java Developer, Frontend Developer
        titles = [v.title for v in result]
        assert "Java Developer" in titles
        assert "Frontend Developer" in titles

    def test_filter_vacancies_by_keywords_case_insensitive(self, sample_vacancies):
        """Тест регистронезависимой фильтрации"""
        result = filter_vacancies_by_keywords(sample_vacancies, ["python"])

        assert len(result) == 3
        assert any("Python" in v.title for v in result)

    def test_filter_vacancies_by_keywords_empty_list(self, sample_vacancies):
        """Тест фильтрации с пустым списком ключевых слов"""
        result = filter_vacancies_by_keywords(sample_vacancies, [])

        assert result == sample_vacancies  # Должен вернуть все вакансии

    def test_filter_vacancies_by_keywords_no_matches(self, sample_vacancies):
        """Тест фильтрации без совпадений"""
        result = filter_vacancies_by_keywords(sample_vacancies, ["Nonexistent"])

        assert result == []

    def test_filter_vacancies_by_salary_min_only(self, sample_vacancies):
        """Тест фильтрации только по минимальной зарплате"""
        result = filter_vacancies_by_salary(sample_vacancies, min_salary=90000)

        assert len(result) == 2  # Python Developer (100k), Python Senior (150k)
        assert all(v.salary >= 90000 for v in result)

    def test_filter_vacancies_by_salary_range(self, sample_vacancies):
        """Тест фильтрации по диапазону зарплат"""
        result = filter_vacancies_by_salary(sample_vacancies, min_salary=70000, max_salary=100000)

        assert len(result) == 3  # Java (80k), Python (100k), Frontend (70k)
        assert all(70000 <= v.salary <= 100000 for v in result)

    def test_filter_vacancies_by_salary_max_only(self, sample_vacancies):
        """Тест фильтрации только по максимальной зарплате"""
        result = filter_vacancies_by_salary(sample_vacancies, max_salary=80000)

        expected_titles = ["Java Developer", "Frontend Developer", "Data Scientist"]
        actual_titles = [v.title for v in result]

        for title in expected_titles:
            assert title in actual_titles

    def test_sort_vacancies_by_salary_descending(self, sample_vacancies):
        """Тест сортировки по зарплате по убыванию"""
        result = sort_vacancies_by_salary(sample_vacancies, reverse=True)

        salaries = [v.salary for v in result]
        assert salaries == sorted(salaries, reverse=True)
        assert result[0].title == "Python Senior"  # Наибольшая зарплата

    def test_sort_vacancies_by_salary_ascending(self, sample_vacancies):
        """Тест сортировки по зарплате по возрастанию"""
        result = sort_vacancies_by_salary(sample_vacancies, reverse=False)

        salaries = [v.salary for v in result]
        assert salaries == sorted(salaries)
        assert result[0].title == "Data Scientist"  # Наименьшая зарплата (0)

    def test_get_top_vacancies(self, sample_vacancies):
        """Тест получения топ N вакансий"""
        result = get_top_vacancies(sample_vacancies, 3)

        assert len(result) == 3
        # Проверяем что отсортированы по убыванию зарплаты
        salaries = [v.salary for v in result]
        assert salaries == sorted(salaries, reverse=True)

    def test_get_top_vacancies_more_than_available(self, sample_vacancies):
        """Тест получения топа больше чем доступно вакансий"""
        result = get_top_vacancies(sample_vacancies, 10)

        assert len(result) == len(sample_vacancies)

    def test_get_top_vacancies_zero(self, sample_vacancies):
        """Тест получения топ 0 вакансий"""
        result = get_top_vacancies(sample_vacancies, 0)

        assert result == []

    def test_print_vacancies_empty_list(self, capsys):
        """Тест вывода пустого списка вакансий"""
        print_vacancies([])

        captured = capsys.readouterr()
        assert "Вакансии не найдены" in captured.out

    def test_print_vacancies_with_data(self, sample_vacancies, capsys):
        """Тест вывода вакансий с данными"""
        print_vacancies(sample_vacancies[:2])

        captured = capsys.readouterr()
        assert "Найдено 2 вакансий" in captured.out
        assert "Python Developer" in captured.out
        assert "Java Developer" in captured.out
        assert "-" * 50 in captured.out  # Разделитель
