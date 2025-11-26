import pytest
from unittest.mock import Mock, patch
import requests
from src.api import AbstractAPI, HeadHunterAPI


class TestAbstractAPI:
    """Тесты для абстрактного класса API"""

    def test_abstract_api_cannot_be_instantiated(self):
        """Тест что абстрактный класс нельзя инстанцировать"""
        with pytest.raises(TypeError):
            AbstractAPI()


class TestHeadHunterAPI:
    """Тесты для HeadHunter API"""

    @pytest.fixture
    def api(self):
        """Фикстура API"""
        return HeadHunterAPI()

    def test_init(self, api):
        """Тест инициализации"""
        assert hasattr(api, '_HeadHunterAPI__base_url')
        assert api._HeadHunterAPI__base_url == "https://api.hh.ru/vacancies"

    @patch('src.api.requests.get')
    def test_get_vacancies_success(self, mock_get, api):
        """Тест успешного получения вакансий"""
        # Мокаем ответ API
        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.json.return_value = {
            "items": [
                {
                    "id": "1",
                    "name": "Python Developer",
                    "alternate_url": "https://hh.ru/vacancy/1",
                    "employer": {"name": "Test Company"},
                    "salary": {"from": 100000, "to": 150000, "currency": "RUR"},
                    "snippet": {"requirement": "Python knowledge"}
                },
                {
                    "id": "2",
                    "name": "Java Developer",
                    "alternate_url": "https://hh.ru/vacancy/2",
                    "employer": {"name": "Another Company"},
                    "salary": {"from": 80000, "to": 120000, "currency": "RUR"},
                    "snippet": {"requirement": "Java knowledge"}
                }
            ]
        }
        mock_get.return_value = mock_response

        result = api.get_vacancies("python", 20)

        assert len(result) == 2
        assert result[0]["name"] == "Python Developer"

        # Проверяем правильность параметров
        expected_params = {
            "text": "python",
            "per_page": 20,
            "area": 113,
            "only_with_salary": False
        }
        mock_get.assert_called_once_with(
            "https://api.hh.ru/vacancies",
            params=expected_params,
            timeout=10
        )

    @patch('src.api.requests.get')
    def test_get_vacancies_connection_error(self, mock_get, api):
        """Тест ошибки подключения"""
        mock_get.side_effect = requests.exceptions.RequestException("Network error")

        with pytest.raises(ConnectionError, match="Ошибка подключения"):
            api.get_vacancies("python")

    @patch('src.api.requests.get')
    def test_get_vacancies_api_error(self, mock_get, api):
        """Тест ошибки API (статус не 200)"""
        mock_response = Mock()
        mock_response.status_code = 404
        mock_get.return_value = mock_response

        with pytest.raises(ConnectionError, match="Ошибка API: статус 404"):
            api.get_vacancies("python")

    @patch('src.api.requests.get')
    def test_get_vacancies_per_page_limit(self, mock_get, api):
        """Тест ограничения per_page до 100"""
        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.json.return_value = {"items": []}
        mock_get.return_value = mock_response

        api.get_vacancies("python", 150)  # Превышаем лимит

        # Проверяем что per_page ограничен до 100
        call_args = mock_get.call_args[1]['params']
        assert call_args['per_page'] == 100

    @patch('src.api.requests.get')
    def test_get_vacancies_empty_response(self, mock_get, api):
        """Тест пустого ответа API"""
        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.json.return_value = {}
        mock_get.return_value = mock_response

        result = api.get_vacancies("nonexistent")

        assert result == []
