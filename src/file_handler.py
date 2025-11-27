import json
import csv
import os
from abc import ABC, abstractmethod
from typing import List, Dict, Any, Optional
from .vacancy import Vacancy


class AbstractFileHandler(ABC):
    """
    Абстрактный класс для работы с файлами вакансий.

    Определяет интерфейс для сохранения, загрузки и удаления вакансий.
    """

    @abstractmethod
    def add_vacancy(self, vacancy: Vacancy) -> None:
        """
        Добавить вакансию в файл.

        Args:
            vacancy: Вакансия для добавления
        """
        pass

    @abstractmethod
    def get_vacancies(self, criteria: Optional[Dict[str, Any]] = None) -> List[Vacancy]:
        """Получить вакансии из файла с возможностью фильтрации."""
        pass

    @abstractmethod
    def delete_vacancy(self, vacancy: Vacancy) -> None:
        """Удалить вакансию из файла."""
        pass


class JSONFileHandler(AbstractFileHandler):
    """
    Класс для работы с JSON файлами.

    Сохраняет вакансии в формате JSON без дублирования.
    """

    def __init__(self, filename: str = "vacancies.json") -> None:
        """
        Инициализация обработчика JSON файлов.

        Args:
            filename: Имя файла для хранения вакансий
        """
        self.__filename = filename

    def _load_data(self) -> List[Dict[str, Any]]:
        """
        Загрузить данные из JSON файла.

        Returns:
            List[Dict[str, Any]]: Список словарей с вакансиями
        """
        if not os.path.exists(self.__filename):
            return []

        try:
            with open(self.__filename, "r", encoding="utf-8") as file:
                return json.load(file)
        except (json.JSONDecodeError, IOError):
            return []

    def _save_data(self, data: List[Dict[str, Any]]) -> None:
        """
        Сохранить данные в JSON файл.

        Args:
            data: Список словарей с вакансиями
        """
        with open(self.__filename, "w", encoding="utf-8") as file:
            json.dump(data, file, ensure_ascii=False, indent=2)

    def add_vacancy(self, vacancy: Vacancy) -> None:
        """
        Добавить вакансию в JSON файл (без дубликатов).

        Args:
            vacancy: Вакансия для добавления
        """
        data = self._load_data()
        vacancy_dict = vacancy.to_dict()

        # Проверяем на дубликаты по ссылке
        if not any(item.get("link") == vacancy_dict["link"] for item in data):
            data.append(vacancy_dict)
            self._save_data(data)

    def get_vacancies(self, criteria: Optional[Dict[str, Any]] = None) -> List[Vacancy]:
        """
        Получить вакансии из JSON файла с фильтрацией.

        Args:
            criteria: Словарь критериев для фильтрации

        Returns:
            List[Vacancy]: Отфильтрованный список вакансий
        """
        data = self._load_data()
        vacancies = [Vacancy.from_dict(item) for item in data]

        if criteria:
            filtered_vacancies = []
            for vacancy in vacancies:
                match = True
                for key, value in criteria.items():
                    if hasattr(vacancy, key):
                        if getattr(vacancy, key) != value:
                            match = False
                            break
                if match:
                    filtered_vacancies.append(vacancy)
            return filtered_vacancies

        return vacancies

    def delete_vacancy(self, vacancy: Vacancy) -> None:
        """
        Удалить вакансию из JSON файла.

        Args:
            vacancy: Вакансия для удаления
        """
        data = self._load_data()
        vacancy_link = vacancy.link

        # Удаляем вакансию с совпадающей ссылкой
        data = [item for item in data if item.get("link") != vacancy_link]
        self._save_data(data)


class CSVFileHandler(AbstractFileHandler):
    """
    Класс для работы с CSV файлами.

    Дополнительный класс для работы с другим форматом файлов.
    """

    def __init__(self, filename: str = "vacancies.csv") -> None:
        """
        Инициализация обработчика CSV файлов.

        Args:
            filename: Имя CSV файла
        """
        self.__filename = filename
        self.__fieldnames = ["title", "link", "salary", "requirement", "employer"]

    def add_vacancy(self, vacancy: Vacancy) -> None:
        """
        Добавить вакансию в CSV файл.

        Args:
            vacancy: Вакансия для добавления
        """
        file_exists = os.path.exists(self.__filename)
        vacancy_dict = vacancy.to_dict()

        # Проверяем на дубликаты
        if file_exists:
            existing_vacancies = self.get_vacancies()
            if any(v.link == vacancy.link for v in existing_vacancies):
                return

        with open(self.__filename, "a", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=self.__fieldnames)
            if not file_exists:
                writer.writeheader()
            writer.writerow(vacancy_dict)

    def get_vacancies(self, criteria: Optional[Dict[str, Any]] = None) -> List[Vacancy]:
        """Получить вакансии из CSV файла"""
        if not os.path.exists(self.__filename):
            return []

        vacancies = []
        with open(self.__filename, "r", encoding="utf-8") as file:
            reader = csv.DictReader(file)
            for row in reader:
                # Проверяем что все нужные поля есть
                if not all(key in row for key in ["title", "link", "salary", "requirement", "employer"]):
                    continue

                # Безопасно преобразуем salary
                try:
                    salary = int(row["salary"]) if row["salary"] and row["salary"].isdigit() else 0
                except (ValueError, KeyError):
                    salary = 0

                vacancy = Vacancy(
                    title=row["title"],
                    link=row["link"],
                    salary=salary,
                    requirement=row["requirement"],
                    employer=row["employer"],
                )
                vacancies.append(vacancy)

        # Применяем фильтрацию если нужно
        if criteria:
            if "min_salary" in criteria:
                vacancies = [v for v in vacancies if v.salary >= criteria["min_salary"]]
            # Добавьте другие фильтры по необходимости

        return vacancies

    def delete_vacancy(self, vacancy: Vacancy) -> None:
        """
        Удалить вакансию из CSV файла.

        Args:
            vacancy: Вакансия для удаления
        """
        vacancies = self.get_vacancies()
        vacancies = [v for v in vacancies if v.link != vacancy.link]

        # Перезаписываем файл
        with open(self.__filename, "w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=self.__fieldnames)
            writer.writeheader()
            for v in vacancies:
                writer.writerow(v.to_dict())
