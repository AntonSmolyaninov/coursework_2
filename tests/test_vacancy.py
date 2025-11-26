import pytest
from src.vacancy import Vacancy


class TestVacancy:
    """Тесты для класса Vacancy"""

    @pytest.fixture
    def sample_vacancy_data(self):
        """Фикстура с данными вакансии"""
        return {
            "title": "Python Developer",
            "link": "https://hh.ru/vacancy/123",
            "salary": 100000,
            "requirement": "Знание Python, Django",
            "employer": "Tech Company"
        }

    @pytest.fixture
    def vacancy(self, sample_vacancy_data):
        """Фикстура вакансии"""
        return Vacancy(**sample_vacancy_data)

    def test_init_with_valid_data(self, sample_vacancy_data):
        """Тест инициализации с корректными данными"""
        vacancy = Vacancy(**sample_vacancy_data)

        assert vacancy.title == "Python Developer"
        assert vacancy.link == "https://hh.ru/vacancy/123"
        assert vacancy.salary == 100000
        assert vacancy.requirement == "Знание Python, Django"
        assert vacancy.employer == "Tech Company"

    def test_init_with_none_values(self):
        """Тест инициализации с None значениями"""
        vacancy = Vacancy(
            title=None,
            link=None,
            salary=None,
            requirement=None,
            employer=None
        )

        assert vacancy.title == "Название не указано"
        assert vacancy.link == "#"
        assert vacancy.salary == 0
        assert vacancy.requirement == "Требования не указаны"
        assert vacancy.employer == "Работодатель не указан"

    def test_validate_title(self):
        """Тест валидации названия"""
        assert Vacancy._validate_title("  Test Title  ") == "Test Title"
        assert Vacancy._validate_title("") == "Название не указано"
        assert Vacancy._validate_title(None) == "Название не указано"
        assert Vacancy._validate_title(123) == "Название не указано"

    def test_validate_link(self):
        """Тест валидации ссылки"""
        assert Vacancy._validate_link("  https://example.com  ") == "https://example.com"
        assert Vacancy._validate_link("") == "#"
        assert Vacancy._validate_link(None) == "#"
        assert Vacancy._validate_link(123) == "#"

    def test_validate_salary_dict(self):
        """Тест валидации зарплаты из словаря"""
        assert Vacancy._validate_salary({"from": 50000}) == 50000
        assert Vacancy._validate_salary({"to": 100000}) == 0
        assert Vacancy._validate_salary({}) == 0

    def test_validate_salary_int(self):
        """Тест валидации зарплаты числом"""
        assert Vacancy._validate_salary(75000) == 75000
        assert Vacancy._validate_salary(0) == 0
        assert Vacancy._validate_salary(-1000) == 0

    def test_validate_salary_none(self):
        """Тест валидации зарплаты None"""
        assert Vacancy._validate_salary(None) == 0

    def test_comparison_operators(self):
        """Тест операторов сравнения"""
        v1 = Vacancy("Job1", "link1", 50000, "req1", "emp1")
        v2 = Vacancy("Job2", "link2", 75000, "req2", "emp2")
        v3 = Vacancy("Job3", "link3", 50000, "req3", "emp3")

        assert v1 < v2
        assert v2 > v1
        assert v1 <= v3
        assert v1 >= v3
        assert not (v1 > v2)
        assert not (v2 < v1)

    def test_equality_by_link(self):
        """Тест сравнения на равенство по ссылке"""
        v1 = Vacancy("Job1", "same_link", 50000, "req1", "emp1")
        v2 = Vacancy("Job2", "same_link", 75000, "req2", "emp2")
        v3 = Vacancy("Job1", "different_link", 50000, "req1", "emp1")

        assert v1 == v2  # Одинаковые ссылки
        assert v1 != v3  # Разные ссылки

    def test_hash(self):
        """Тест хеширования по ссылке"""
        v1 = Vacancy("Job1", "link1", 50000, "req1", "emp1")
        v2 = Vacancy("Job2", "link1", 75000, "req2", "emp2")

        assert hash(v1) == hash(v2)  # Одинаковые ссылки -> одинаковый хеш

    def test_to_dict(self, vacancy):
        """Тест преобразования в словарь"""
        result = vacancy.to_dict()

        expected = {
            "title": "Python Developer",
            "link": "https://hh.ru/vacancy/123",
            "salary": 100000,
            "requirement": "Знание Python, Django",
            "employer": "Tech Company"
        }

        assert result == expected

    def test_from_dict(self, sample_vacancy_data):
        """Тест создания из словаря"""
        vacancy = Vacancy.from_dict(sample_vacancy_data)

        assert vacancy.title == "Python Developer"
        assert vacancy.salary == 100000

    def test_from_hh_vacancy(self):
        """Тест создания из данных HH API"""
        hh_data = {
            "name": "Senior Python Developer",
            "alternate_url": "https://hh.ru/vacancy/456",
            "salary": {"from": 150000},
            "snippet": {"requirement": "5+ лет опыта"},
            "employer": {"name": "Big Tech Corp"}
        }

        vacancy = Vacancy.from_hh_vacancy(hh_data)

        assert vacancy.title == "Senior Python Developer"
        assert vacancy.link == "https://hh.ru/vacancy/456"
        assert vacancy.salary == 150000
        assert vacancy.requirement == "5+ лет опыта"
        assert vacancy.employer == "Big Tech Corp"

    def test_from_hh_vacancy_missing_fields(self):
        """Тест создания из неполных данных HH API"""
        hh_data = {
            "name": "Developer",
        }

        vacancy = Vacancy.from_hh_vacancy(hh_data)

        assert vacancy.title == "Developer"
        assert vacancy.link == "#"
        assert vacancy.salary == 0
        assert vacancy.requirement == "Требования не указаны"
        assert vacancy.employer == "Работодатель не указан"

    def test_str_representation(self, vacancy):
        """Тест строкового представления"""
        result = str(vacancy)

        assert "Python Developer" in result
        assert "Tech Company" in result
        assert "100,000 ₽" in result
        assert "https://hh.ru/vacancy/123" in result
        assert "Знание Python, Django" in result

    def test_repr_representation(self, vacancy):
        """Тест repr представления"""
        result = repr(vacancy)
        assert "Vacancy" in result
        assert "Python Developer" in result
        assert "100000" in result

    def test_slots_memory_optimization(self):
        """Тест использования __slots__"""
        vacancy = Vacancy("Test", "link", 0, "req", "emp")

        # Проверяем что __dict__ отсутствует (из-за __slots__)
        assert not hasattr(vacancy, '__dict__')

        # Проверяем что нельзя добавить новый атрибут
        with pytest.raises(AttributeError):
            vacancy.new_attribute = "test"