from typing import Dict, Any, List, Optional


class Vacancy:
    """Класс для представления вакансии"""

    __slots__ = ['_title', '_url', '_salary_from', '_salary_to', '_currency',
                 '_description', '_requirements', '_experience', '_employer']

    def __init__(self, title: str, url: str, salary_from: Optional[int] = None,
                 salary_to: Optional[int] = None, currency: str = "RUR",
                 description: str = "", requirements: str = "",
                 experience: str = "", employer: str = ""):
        self._title = self._validate_title(title)
        self._url = self._validate_url(url)
        self._salary_from = self._validate_salary(salary_from)
        self._salary_to = self._validate_salary(salary_to)
        self._currency = currency
        self._description = description
        self._requirements = requirements
        self._experience = experience
        self._employer = employer

    def _validate_title(self, title: str) -> str:
        """Валидация названия вакансии"""
        if not title or not isinstance(title, str):
            return "Название не указано"
        return title

    def _validate_url(self, url: str) -> str:
        """Валидация URL вакансии"""
        if not url or not isinstance(url, str) or not url.startswith(('http://', 'https://')):
            return "URL не указан или невалиден"
        return url

    def _validate_salary(self, salary: Optional[int]) -> int:
        """Валидация зарплаты"""
        if salary is None or not isinstance(salary, (int, float)) or salary < 0:
            return 0
        return int(salary)

    @property
    def title(self) -> str:
        return self._title

    @property
    def url(self) -> str:
        return self._url

    @property
    def salary_from(self) -> int:
        return self._salary_from

    @property
    def salary_to(self) -> int:
        return self._salary_to

    @property
    def currency(self) -> str:
        return self._currency

    @property
    def description(self) -> str:
        return self._description

    @property
    def requirements(self) -> str:
        return self._requirements

    @property
    def experience(self) -> str:
        return self._experience

    @property
    def employer(self) -> str:
        return self._employer

    @property
    def avg_salary(self) -> float:
        """Средняя зарплата"""
        if self._salary_from and self._salary_to:
            return (self._salary_from + self._salary_to) / 2
        elif self._salary_from:
            return float(self._salary_from)
        elif self._salary_to:
            return float(self._salary_to)
        return 0.0

    @property
    def has_salary(self) -> bool:
        """Есть ли информация о зарплате"""
        return self._salary_from > 0 or self._salary_to > 0

    def __str__(self) -> str:
        salary_info = "Зарплата не указана"
        if self._salary_from or self._salary_to:
            salary_parts = []
            if self._salary_from:
                salary_parts.append(f"от {self._salary_from}")
            if self._salary_to:
                salary_parts.append(f"до {self._salary_to}")
            salary_info = f"{' '.join(salary_parts)} {self._currency}"

        return (f"Вакансия: {self._title}\n"
                f"Компания: {self._employer}\n"
                f"Зарплата: {salary_info}\n"
                f"Опыт: {self._experience}\n"
                f"Ссылка: {self._url}\n")

    def __repr__(self) -> str:
        return f"Vacancy('{self._title}', '{self._url}', {self._salary_from}, {self._salary_to})"

    # Методы сравнения по зарплате
    def __eq__(self, other) -> bool:
        if not isinstance(other, Vacancy):
            return NotImplemented
        return self.avg_salary == other.avg_salary

    def __lt__(self, other) -> bool:
        if not isinstance(other, Vacancy):
            return NotImplemented
        return self.avg_salary < other.avg_salary

    def __le__(self, other) -> bool:
        if not isinstance(other, Vacancy):
            return NotImplemented
        return self.avg_salary <= other.avg_salary

    def __gt__(self, other) -> bool:
        if not isinstance(other, Vacancy):
            return NotImplemented
        return self.avg_salary > other.avg_salary

    def __ge__(self, other) -> bool:
        if not isinstance(other, Vacancy):
            return NotImplemented
        return self.avg_salary >= other.avg_salary

    def to_dict(self) -> Dict[str, Any]:
        """Преобразовать вакансию в словарь"""
        return {
            'title': self._title,
            'url': self._url,
            'salary_from': self._salary_from,
            'salary_to': self._salary_to,
            'currency': self._currency,
            'description': self._description,
            'requirements': self._requirements,
            'experience': self._experience,
            'employer': self._employer
        }

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'Vacancy':
        """Создать вакансию из словаря"""
        return cls(
            title=data.get('title', ''),
            url=data.get('url', ''),
            salary_from=data.get('salary_from'),
            salary_to=data.get('salary_to'),
            currency=data.get('currency', 'RUR'),
            description=data.get('description', ''),
            requirements=data.get('requirements', ''),
            experience=data.get('experience', ''),
            employer=data.get('employer', '')
        )

    @classmethod
    def cast_to_object_list(cls, vacancies_data: List[Dict[str, Any]]) -> List['Vacancy']:
        """Преобразовать список данных JSON в список объектов Vacancy"""
        vacancies = []
        for vacancy_data in vacancies_data:
            try:
                # Обработка зарплаты из API HH
                salary_info = vacancy_data.get('salary')
                salary_from = salary_info.get('from') if salary_info else None
                salary_to = salary_info.get('to') if salary_info else None
                currency = salary_info.get('currency', 'RUR') if salary_info else 'RUR'

                # Обработка описания
                snippet = vacancy_data.get('snippet', {})
                description = snippet.get('requirement', '') or snippet.get('responsibility', '')

                vacancy = cls(
                    title=vacancy_data.get('name', ''),
                    url=vacancy_data.get('alternate_url', ''),
                    salary_from=salary_from,
                    salary_to=salary_to,
                    currency=currency,
                    description=description,
                    requirements=snippet.get('requirement', ''),
                    experience=vacancy_data.get('experience', {}).get('name', ''),
                    employer=vacancy_data.get('employer', {}).get('name', '')
                )
                vacancies.append(vacancy)
            except Exception as e:
                print(f"Ошибка при создании вакансии: {e}")
                continue

        return vacancies
