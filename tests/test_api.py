import pytest
from unittest.mock import patch, Mock
import requests  # Добавляем импорт requests
from src.api import HeadHunterAPI, VacancyAPI


class TestHeadHunterAPI:
    """Тесты для класса HeadHunterAPI"""

    @pytest.fixture
    def api(self):
        return HeadHunterAPI()

    def test_is_instance_of_abstract_class(self, api):
        """Тест, что HeadHunterAPI наследуется от VacancyAPI"""
        assert isinstance(api, VacancyAPI)

    @patch('src.api.requests.get')
    def test_get_vacancies_success(self, mock_get, api):
        """Тест успешного получения вакансий"""
        mock_response = Mock()
        mock_response.json.return_value = {
            "items": [
                {
                    "name": "Python Developer",
                    "alternate_url": "https://hh.ru/vacancy/123",
                    "salary": {"from": 100000, "to": 150000, "currency": "RUR"},
                    "snippet": {"requirement": "Python experience", "responsibility": "Development"},
                    "experience": {"name": "1-3 years"},
                    "employer": {"name": "Test Company"}
                }
            ]
        }
        mock_response.raise_for_status.return_value = None
        mock_get.return_value = mock_response

        vacancies = api.get_vacancies("Python")

        assert len(vacancies) == 1
        assert vacancies[0]["name"] == "Python Developer"
        mock_get.assert_called_once()

    @patch('src.api.requests.get')
    def test_get_vacancies_empty(self, mock_get, api):
        """Тест получения пустого списка вакансий"""
        mock_response = Mock()
        mock_response.json.return_value = {"items": []}
        mock_response.raise_for_status.return_value = None
        mock_get.return_value = mock_response

        vacancies = api.get_vacancies("NonExistentQuery")

        assert len(vacancies) == 0

    @patch('src.api.requests.get')
    def test_get_vacancies_with_per_page(self, mock_get, api):
        """Тест получения вакансий с указанием количества"""
        mock_response = Mock()
        mock_response.json.return_value = {"items": []}
        mock_response.raise_for_status.return_value = None
        mock_get.return_value = mock_response

        api.get_vacancies("Python", per_page=50)

        # Проверяем, что параметр per_page передается в API
        call_args = mock_get.call_args
        assert call_args[1]['params']['per_page'] == 50

    @patch('src.api.requests.get')
    def test_connect_to_api_success(self, mock_get, api):
        """Тест успешного подключения к API"""
        mock_response = Mock()
        mock_response.json.return_value = {"test": "data"}
        mock_response.raise_for_status.return_value = None
        mock_get.return_value = mock_response

        result = api._connect_to_api("https://test.com", {})

        assert result == {"test": "data"}

    @patch('src.api.requests.get')
    def test_connect_to_api_failure(self, mock_get, api):
        """Тест неудачного подключения к API"""
        mock_get.side_effect = requests.exceptions.RequestException("Connection error")

        result = api._connect_to_api("https://test.com", {})

        assert result == {}
