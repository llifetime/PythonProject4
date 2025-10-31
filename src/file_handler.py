from abc import ABC, abstractmethod
import json
import os
from typing import List, Dict, Any, Optional
from .vacancy import Vacancy


class FileHandler(ABC):
    """Абстрактный класс для работы с файлами"""

    @abstractmethod
    def add_vacancy(self, vacancy: Vacancy) -> None:
        """Добавить вакансию в файл"""
        pass

    @abstractmethod
    def get_vacancies(self, criteria: Optional[Dict[str, Any]] = None) -> List[Vacancy]:
        """Получить вакансии из файла по критериям"""
        pass

    @abstractmethod
    def delete_vacancy(self, vacancy: Vacancy) -> None:
        """Удалить вакансию из файла"""
        pass

    @abstractmethod
    def clear_file(self) -> None:
        """Очистить файл"""
        pass


class JSONSaver(FileHandler):
    """Класс для сохранения вакансий в JSON-файл"""

    def __init__(self, filename: str = "vacancies.json"):
        self._filename = filename
        self._ensure_file_exists()

    def _ensure_file_exists(self) -> None:
        """Убедиться, что файл существует"""
        if not os.path.exists(self._filename):
            with open(self._filename, 'w', encoding='utf-8') as f:
                json.dump([], f)

    def _read_vacancies(self) -> List[Dict[str, Any]]:
        """Прочитать вакансии из файла"""
        try:
            with open(self._filename, 'r', encoding='utf-8') as f:
                return json.load(f)
        except (json.JSONDecodeError, FileNotFoundError):
            return []

    def _write_vacancies(self, vacancies: List[Dict[str, Any]]) -> None:
        """Записать вакансии в файл"""
        with open(self._filename, 'w', encoding='utf-8') as f:
            json.dump(vacancies, f, ensure_ascii=False, indent=2)

    def _is_duplicate(self, vacancy: Vacancy, existing_vacancies: List[Dict[str, Any]]) -> bool:
        """Проверить, является ли вакансия дубликатом"""
        vacancy_dict = vacancy.to_dict()
        for existing in existing_vacancies:
            if (existing['title'] == vacancy_dict['title']
                    and existing['employer'] == vacancy_dict['employer']
                    and existing['url'] == vacancy_dict['url']):
                return True
        return False

    def add_vacancy(self, vacancy: Vacancy) -> None:
        """Добавить вакансию в JSON-файл"""
        vacancies_data = self._read_vacancies()
        vacancy_dict = vacancy.to_dict()

        # Проверка на дубликаты
        if not self._is_duplicate(vacancy, vacancies_data):
            vacancies_data.append(vacancy_dict)
            self._write_vacancies(vacancies_data)

    def add_vacancies(self, vacancies: List[Vacancy]) -> None:
        """Добавить список вакансий в файл"""
        for vacancy in vacancies:
            self.add_vacancy(vacancy)

    def get_vacancies(self, criteria: Optional[Dict[str, Any]] = None) -> List[Vacancy]:
        """Получить вакансии из JSON-файла по критериям"""
        vacancies_data = self._read_vacancies()
        vacancies = [Vacancy.from_dict(data) for data in vacancies_data]

        if not criteria:
            return vacancies

        filtered_vacancies = []
        for vacancy in vacancies:
            matches = True
            for key, value in criteria.items():
                vacancy_value = getattr(vacancy, key, None)
                if vacancy_value is None or str(value).lower() not in str(vacancy_value).lower():
                    matches = False
                    break
            if matches:
                filtered_vacancies.append(vacancy)

        return filtered_vacancies

    def delete_vacancy(self, vacancy: Vacancy) -> None:
        """Удалить вакансию из JSON-файла"""
        vacancies_data = self._read_vacancies()
        vacancy_dict = vacancy.to_dict()

        # Удаление по нескольким критериям для надежности
        vacancies_data = [v for v in vacancies_data
                          if not (v['title'] == vacancy_dict['title']
                                  and v['employer'] == vacancy_dict['employer']
                                  and v['url'] == vacancy_dict['url'])]

        self._write_vacancies(vacancies_data)

    def clear_file(self) -> None:
        """Очистить JSON-файл"""
        self._write_vacancies([])
