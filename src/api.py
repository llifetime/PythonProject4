from abc import ABC, abstractmethod
import requests
from typing import Dict, List, Any


class VacancyAPI(ABC):
    """Абстрактный класс для работы с API сервисов с вакансиями"""

    @abstractmethod
    def get_vacancies(self, search_query: str, per_page: int = 100) -> List[Dict[str, Any]]:
        """Получить вакансии по поисковому запросу"""
        pass


class HeadHunterAPI(VacancyAPI):
    """Класс для работы с API HeadHunter"""

    def __init__(self):
        self._base_url = "https://api.hh.ru/vacancies"

    def _connect_to_api(self, url: str, params: Dict[str, Any]) -> Dict[str, Any]:
        """Приватный метод для подключения к API HH"""
        try:
            response = requests.get(url, params=params, timeout=10)
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            print(f"Ошибка при подключении к API: {e}")
            return {}
        except Exception as e:
            print(f"Неожиданная ошибка: {e}")
            return {}

    def get_vacancies(self, search_query: str, per_page: int = 100) -> List[Dict[str, Any]]:
        """Получить вакансии с hh.ru по поисковому запросу"""
        params = {
            "text": search_query,
            "per_page": per_page,
            "area": 113,  # Россия
            "only_with_salary": True
        }

        data = self._connect_to_api(self._base_url, params)
        return data.get("items", [])
