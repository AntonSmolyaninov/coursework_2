from typing import Any, Dict, Optional, Union


class Vacancy:
    """
    Класс для представления вакансии.

    Содержит информацию о вакансии: название, ссылку, зарплату,
    требования и работодателя. Поддерживает сравнение по зарплате.
    """

    __slots__ = ("_title", "_link", "_salary", "_requirement", "_employer")

    def __init__(
            self,
            title: str,
            link: str,
            salary: Union[Dict[str, Any], int, None],
            requirement: Optional[str] = None,
            employer: Optional[str] = None
    ) -> None:
        """
        Инициализация вакансии.
            title: Название вакансии
            link: Ссылка на вакансию
            salary: Зарплата (словарь с from/to или число)
            requirement: Требования к кандидату
            employer: Название компании
        """
        self._title = self._validate_title(title)
        self._link = self._validate_link(link)
        self._salary = self._validate_salary(salary)
        self._requirement = requirement or "Требования не указаны"
        self._employer = employer or "Работодатель не указан"

    @staticmethod
    def _validate_title(title: Any) -> str:
        """Валидация названия вакансии."""
        if not isinstance(title, str) or not title.strip():
            return "Название не указано"
        return title.strip()

    @staticmethod
    def _validate_link(link: Any) -> str:
        """Валидация ссылки на вакансию."""
        if not isinstance(link, str) or not link.strip():
            return "#"
        return link.strip()

    @staticmethod
    def _validate_salary(salary: Union[Dict[str, Any], int, None]) -> int:
        """Валидация и извлечение зарплаты."""
        if isinstance(salary, dict):
            return salary.get("from", 0) or 0
        elif isinstance(salary, (int, float)) and salary > 0:
            return int(salary)
        return 0

    @property
    def title(self) -> str:
        """Получить название вакансии."""
        return self._title

    @property
    def link(self) -> str:
        """Получить ссылку на вакансию."""
        return self._link

    @property
    def salary(self) -> int:
        """Получить зарплату."""
        return self._salary

    @property
    def requirement(self) -> str:
        """Получить требования."""
        return self._requirement

    @property
    def employer(self) -> str:
        """Получить название работодателя."""
        return self._employer

    def __lt__(self, other: 'Vacancy') -> bool:
        """Сравнение 'меньше' по зарплате."""
        if not isinstance(other, Vacancy):
            return NotImplemented
        return self.salary < other.salary

    def __le__(self, other: 'Vacancy') -> bool:
        """Сравнение 'меньше или равно' по зарплате."""
        if not isinstance(other, Vacancy):
            return NotImplemented
        return self.salary <= other.salary

    def __gt__(self, other: 'Vacancy') -> bool:
        """Сравнение 'больше' по зарплате."""
        if not isinstance(other, Vacancy):
            return NotImplemented
        return self.salary > other.salary

    def __ge__(self, other: 'Vacancy') -> bool:
        """Сравнение 'больше или равно' по зарплате."""
        if not isinstance(other, Vacancy):
            return NotImplemented
        return self.salary >= other.salary

    def __eq__(self, other: object) -> bool:
        """Сравнение на равенство по ссылке."""
        if not isinstance(other, Vacancy):
            return NotImplemented
        return self.link == other.link

    def __hash__(self) -> int:
        """Хеш по ссылке на вакансию."""
        return hash(self.link)

    def to_dict(self) -> Dict[str, Any]:
        """Преобразовать вакансию в словарь."""
        return {
            "title": self._title,
            "link": self._link,
            "salary": self._salary,
            "requirement": self._requirement,
            "employer": self._employer
        }

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'Vacancy':
        """Создать вакансию из словаря."""
        return cls(
            title=data.get("title", ""),
            link=data.get("link", ""),
            salary=data.get("salary", 0),
            requirement=data.get("requirement"),
            employer=data.get("employer")
        )

    @classmethod
    def from_hh_vacancy(cls, hh_data: Dict[str, Any]) -> 'Vacancy':
        """Создать вакансию из данных HeadHunter API."""
        snippet = hh_data.get("snippet", {})
        employer = hh_data.get("employer", {})

        return cls(
            title=hh_data.get("name", ""),
            link=hh_data.get("alternate_url", ""),
            salary=hh_data.get("salary"),
            requirement=snippet.get("requirement"),
            employer=employer.get("name")
        )

    def __str__(self) -> str:
        """Строковое представление вакансии."""
        salary_str = f"{self.salary:,} ₽" if self.salary > 0 else "Не указана"
        return (
            f"{self.title}\n"
            f"Компания: {self.employer}\n"
            f"Зарплата: {salary_str}\n"
            f"Ссылка: {self.link}\n"
            f"Требования: {self.requirement}"
        )

    def __repr__(self) -> str:
        """Представление объекта для отладки."""
        return f"Vacancy(title='{self.title}', salary={self.salary})"
