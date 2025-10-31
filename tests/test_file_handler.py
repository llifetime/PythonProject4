import pytest
import os
import sys
from src import Vacancy
from src import JSONSaver, FileHandler
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


class TestJSONSaver:
    """Тесты для класса JSONSaver"""

    @pytest.fixture
    def saver(self):
        filename = "test_vacancies.json"
        saver = JSONSaver(filename)
        yield saver
        # Очистка после теста
        if os.path.exists(filename):
            os.remove(filename)

    @pytest.fixture
    def sample_vacancy(self):
        return Vacancy(
            title="Test Developer",
            url="https://hh.ru/vacancy/999",
            salary_from=100000,
            salary_to=150000,
            employer="Test Company"
        )

    def test_is_instance_of_abstract_class(self, saver):
        """Тест, что JSONSaver наследуется от FileHandler"""
        assert isinstance(saver, FileHandler)

    def test_file_creation(self, saver):
        """Тест создания файла при инициализации"""
        assert os.path.exists(saver._filename)

    def test_add_vacancy(self, saver, sample_vacancy):
        """Тест добавления вакансии"""
        saver.add_vacancy(sample_vacancy)
        vacancies = saver.get_vacancies()

        assert len(vacancies) == 1
        assert vacancies[0].title == "Test Developer"
        assert vacancies[0].salary_from == 100000

    def test_duplicate_prevention(self, saver, sample_vacancy):
        """Тест предотвращения дублирования"""
        saver.add_vacancy(sample_vacancy)
        saver.add_vacancy(sample_vacancy)  # Попытка добавить дубликат

        vacancies = saver.get_vacancies()
        assert len(vacancies) == 1  # Дубликат не добавлен

    def test_add_multiple_vacancies(self, saver):
        """Тест добавления нескольких вакансий"""
        vacancies = [
            Vacancy("Dev 1", "url1", 50000, 70000),
            Vacancy("Dev 2", "url2", 80000, 100000),
            Vacancy("Dev 3", "url3", 120000, 150000)
        ]

        saver.add_vacancies(vacancies)
        saved_vacancies = saver.get_vacancies()

        assert len(saved_vacancies) == 3

    def test_delete_vacancy(self, saver, sample_vacancy):
        """Тест удаления вакансии"""
        saver.add_vacancy(sample_vacancy)
        saver.delete_vacancy(sample_vacancy)

        vacancies = saver.get_vacancies()
        assert len(vacancies) == 0

    def test_filter_vacancies(self, saver, sample_vacancy):
        """Тест фильтрации вакансий"""
        saver.add_vacancy(sample_vacancy)

        # Фильтрация по title
        vacancies = saver.get_vacancies({"title": "Test"})
        assert len(vacancies) == 1

        # Фильтрация по employer
        vacancies = saver.get_vacancies({"employer": "Test Company"})
        assert len(vacancies) == 1

        # Фильтрация по несуществующему критерию
        vacancies = saver.get_vacancies({"title": "Nonexistent"})
        assert len(vacancies) == 0

    def test_clear_file(self, saver, sample_vacancy):
        """Тест очистки файла"""
        saver.add_vacancy(sample_vacancy)
        saver.clear_file()

        vacancies = saver.get_vacancies()
        assert len(vacancies) == 0

    def test_read_empty_file(self, saver):
        """Тест чтения пустого файла"""
        vacancies = saver.get_vacancies()
        assert len(vacancies) == 0

    def test_file_persistence(self, saver, sample_vacancy):
        """Тест сохранения данных между сессиями"""
        saver.add_vacancy(sample_vacancy)

        # Создаем новый экземпляр для проверки сохранения
        new_saver = JSONSaver(saver._filename)
        vacancies = new_saver.get_vacancies()

        assert len(vacancies) == 1
        assert vacancies[0].title == "Test Developer"
