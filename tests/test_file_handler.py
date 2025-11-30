import pytest
import os
import tempfile
import json
import csv
from unittest.mock import patch, mock_open
from src.file_handler import AbstractFileHandler, JSONFileHandler, CSVFileHandler
from src.vacancy import Vacancy


class TestAbstractFileHandler:
    """Тесты для абстрактного файл-хэндлера"""

    def test_abstract_file_handler_cannot_be_instantiated(self):
        """Тест что абстрактный класс нельзя инстанцировать"""
        with pytest.raises(TypeError):
            AbstractFileHandler()


class TestJSONFileHandler:
    """Тесты для JSON файл-хэндлера"""

    @pytest.fixture
    def temp_json_file(self):
        """Временный JSON файл для тестов"""
        fd, path = tempfile.mkstemp(suffix=".json")
        os.close(fd)
        yield path
        # Очистка после теста
        if os.path.exists(path):
            os.unlink(path)

    @pytest.fixture
    def json_handler(self, temp_json_file):
        """Фикстура JSON обработчика"""
        return JSONFileHandler(temp_json_file)

    @pytest.fixture
    def sample_vacancy(self):
        """Образец вакансии для тестов"""
        return Vacancy(
            title="Data Scientist",
            link="https://example.com/vacancy/1",
            salary=120000,
            requirement="Python, ML",
            employer="AI Company",
        )

    def test_init_json(self, temp_json_file):
        """Тест инициализации JSON обработчика"""
        handler = JSONFileHandler(temp_json_file)
        assert handler._JSONFileHandler__filename == temp_json_file

    def test_add_vacancy_json(self, json_handler, sample_vacancy):
        """Тест добавления вакансии в JSON"""
        json_handler.add_vacancy(sample_vacancy)

        vacancies = json_handler.get_vacancies()
        assert len(vacancies) == 1
        assert vacancies[0].title == "Data Scientist"
        assert vacancies[0].salary == 120000

    def test_add_vacancy_json_no_duplicates(self, json_handler, sample_vacancy):
        """Тест предотвращения дубликатов в JSON"""
        json_handler.add_vacancy(sample_vacancy)
        json_handler.add_vacancy(sample_vacancy)

        vacancies = json_handler.get_vacancies()
        assert len(vacancies) == 1

    def test_delete_vacancy_json(self, json_handler, sample_vacancy):
        """Тест удаления вакансии из JSON"""
        json_handler.add_vacancy(sample_vacancy)
        assert len(json_handler.get_vacancies()) == 1

        json_handler.delete_vacancy(sample_vacancy)
        assert len(json_handler.get_vacancies()) == 0

    def test_get_vacancies_empty_file(self, json_handler):
        """Тест получения вакансий из пустого файла"""
        vacancies = json_handler.get_vacancies()
        assert vacancies == []

    def test_get_vacancies_criteria_filter(self, json_handler):
        """Тест фильтрации вакансий по критериям"""
        vacancy1 = Vacancy("Python Dev", "https://example.com/1", 100000, "Python", "Company A")
        vacancy2 = Vacancy("Java Dev", "https://example.com/2", 80000, "Java", "Company B")

        json_handler.add_vacancy(vacancy1)
        json_handler.add_vacancy(vacancy2)

        # Фильтр по минимальной зарплате
        high_salary_vacancies = json_handler.get_vacancies({"min_salary": 90000})
        assert len(high_salary_vacancies) == 2
        assert high_salary_vacancies[0].title == "Python Dev"


class TestCSVFileHandler:
    """Тесты для CSV файл-хэндлера"""

    @pytest.fixture
    def temp_csv_file(self):
        """Временный CSV файл для тестов"""
        fd, path = tempfile.mkstemp(suffix=".csv")
        os.close(fd)
        yield path
        # Очистка после теста
        if os.path.exists(path):
            os.unlink(path)

    @pytest.fixture
    def csv_handler(self, temp_csv_file):
        """Фикстура CSV обработчика"""
        return CSVFileHandler(temp_csv_file)

    @pytest.fixture
    def sample_vacancy(self):
        """Образец вакансии для тестов"""
        return Vacancy(
            title="Data Scientist",
            link="https://example.com/vacancy/1",
            salary=120000,
            requirement="Python, ML",
            employer="AI Company",
        )

    def test_init_csv(self, temp_csv_file):
        """Тест инициализации CSV обработчика"""
        handler = CSVFileHandler(temp_csv_file)
        assert handler._CSVFileHandler__filename == temp_csv_file

    def test_add_vacancy_csv_no_duplicates(self, csv_handler, sample_vacancy):
        """Тест предотвращения дубликатов в CSV"""
        csv_handler.add_vacancy(sample_vacancy)
        csv_handler.add_vacancy(sample_vacancy)

        # Читаем файл напрямую
        with open(csv_handler._CSVFileHandler__filename, "r", encoding="utf-8") as file:
            reader = csv.DictReader(file)
            rows = list(reader)
            assert len(rows) == 1  # Дубликат не должен добавиться

    def test_get_vacancies_empty_csv_file(self, csv_handler):
        """Тест получения вакансий из несуществующего CSV файла"""
        vacancies = csv_handler.get_vacancies()
        assert vacancies == []
