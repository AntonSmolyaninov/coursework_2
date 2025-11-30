from abc import ABC, abstractmethod
import requests
from typing import List, Dict, Any, Optional


class AbstractAPI(ABC):
    """
    Абстрактный класс для работы с API сервисов вакансий.

    Определяет интерфейс для получения вакансий с различных платформ.
    """

    @abstractmethod
    def _connect(self, params: Dict[str, Any]) -> requests.Response:
        """
        Приватный метод для подключения к API.

        Args:
            params: Параметры запроса

        Returns:
            requests.Response: Ответ от API
        """
        pass

    @abstractmethod
    def get_vacancies(self, keyword: str, per_page: int = 20) -> List[Dict[str, Any]]:
        """
        Получить список вакансий по ключевому слову.

        Args:
            keyword: Ключевое слово для поиска
            per_page: Количество вакансий на страницу

        Returns:
            List[Dict[str, Any]]: Список словарей с данными вакансий
        """
        pass


class HeadHunterAPI(AbstractAPI):
    """
    Класс для работы с API HeadHunter.

    Наследуется от AbstractAPI и реализует методы для получения
    вакансий с платформы hh.ru.
    """

    def __init__(self) -> None:
        """Инициализация API клиента HeadHunter."""
        self.__base_url: str = "https://api.hh.ru/vacancies"

    def _connect(self, params: Dict[str, Any]) -> requests.Response:
        """
        Приватный метод подключения к API HeadHunter.

        Args:
            params: Параметры для запроса

        Returns:
            requests.Response: Ответ от API

        Raises:
            ConnectionError: Если не удалось подключиться к API
        """
        try:
            response = requests.get(self.__base_url, params=params, timeout=10)
            if response.status_code != 200:
                raise ConnectionError(f"Ошибка API: статус {response.status_code}")
            return response
        except requests.exceptions.RequestException as e:
            raise ConnectionError(f"Ошибка подключения: {e}")

    def get_vacancies(self, keyword: str, per_page: int = 20) -> List[Dict[str, Any]]:
        """
        Получить вакансии с HeadHunter по ключевому слову.

        Args:
            keyword: Ключевое слово для поиска вакансий
            per_page: Количество вакансий на страницу (макс. 100)

        Returns:
            List[Dict[str, Any]]: Список вакансий в формате JSON
        """
        # Формируем параметры запроса
        params = {
            "text": keyword,
            "per_page": min(per_page, 100),  # API hh.ru ограничивает до 100
            "area": 113,  # Россия
            "only_with_salary": False,
        }

        # Подключаемся к API
        response = self._connect(params)
        data = response.json()

        # Возвращаем список вакансий
        return data.get("items", [])
