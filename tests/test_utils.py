import pytest
from src.vacancy import Vacancy
from src.utils import (filter_vacancies, get_vacancies_by_salary,
                       sort_vacancies, get_top_vacancies, print_vacancies)


class TestUtils:
    """Тесты для вспомогательных функций"""

    @pytest.fixture
    def sample_vacancies(self):
        return [
            Vacancy("Python Developer", "https://hh.ru/vacancy/1", 100000, 150000,
                    description="Python experience required"),
            Vacancy("Java Developer", "https://hh.ru/vacancy/2", 120000, 180000,
                    description="Java programming and Spring framework"),
            Vacancy("Intern", "https://hh.ru/vacancy/3",
                    description="Learning position for students"),
            Vacancy("Senior Python", "https://hh.ru/vacancy/4", 200000, 250000,
                    description="Senior Python developer with Django")
        ]

    def test_filter_vacancies_with_keywords(self, sample_vacancies):
        """Тест фильтрации по ключевым словам"""
        filtered = filter_vacancies(sample_vacancies, ["python"])
        assert len(filtered) == 2
        titles = [v.title for v in filtered]
        assert "Python Developer" in titles
        assert "Senior Python" in titles
        assert "Java Developer" not in titles

    def test_filter_vacancies_multiple_keywords(self, sample_vacancies):
        """Тест фильтрации по нескольким ключевым словам"""
        filtered = filter_vacancies(sample_vacancies, ["spring", "django"])
        assert len(filtered) == 2
        titles = [v.title for v in filtered]
        assert "Java Developer" in titles
        assert "Senior Python" in titles

    def test_filter_vacancies_no_keywords(self, sample_vacancies):
        """Тест фильтрации без ключевых слов"""
        filtered = filter_vacancies(sample_vacancies, [])
        assert len(filtered) == 4

    def test_filter_vacancies_no_matches(self, sample_vacancies):
        """Тест фильтрации без совпадений"""
        filtered = filter_vacancies(sample_vacancies, ["ruby", "php"])
        assert len(filtered) == 0

    def test_get_vacancies_by_salary_valid_range(self, sample_vacancies):
        """Тест фильтрации по валидному диапазону зарплат"""
        filtered = get_vacancies_by_salary(sample_vacancies, "110000-160000")
        assert len(filtered) == 2
        titles = [v.title for v in filtered]
        assert "Python Developer" in titles  # 125000
        assert "Java Developer" in titles  # 150000
        assert "Intern" not in titles  # 0
        assert "Senior Python" not in titles  # 225000

    def test_get_vacancies_by_salary_no_range(self, sample_vacancies):
        """Тест фильтрации без указания диапазона"""
        filtered = get_vacancies_by_salary(sample_vacancies, "")
        assert len(filtered) == 3  # Все кроме Intern (у которого зарплата 0)

    def test_get_vacancies_by_salary_invalid_format(self, sample_vacancies):
        """Тест фильтрации с невалидным форматом диапазона"""
        filtered = get_vacancies_by_salary(sample_vacancies, "invalid-format")
        # Должны вернуться все вакансии с зарплатой (3 из 4)
        assert len(filtered) == 3
        titles = [v.title for v in filtered]
        assert "Python Developer" in titles
        assert "Java Developer" in titles
        assert "Senior Python" in titles
        assert "Intern" not in titles

    def test_get_vacancies_by_salary_reversed_range(self, sample_vacancies):
        """Тест фильтрации с обратным диапазоном"""
        filtered = get_vacancies_by_salary(sample_vacancies, "160000-110000")
        # При обратном диапазоне должны вернуться все вакансии с зарплатой
        assert len(filtered) == 3
        titles = [v.title for v in filtered]
        assert "Python Developer" in titles
        assert "Java Developer" in titles
        assert "Senior Python" in titles
        assert "Intern" not in titles

    def test_get_vacancies_by_salary_partial_format(self, sample_vacancies):
        """Тест фильтрации с частичным форматом"""
        # Только одно число
        filtered = get_vacancies_by_salary(sample_vacancies, "100000")
        assert len(filtered) == 3

        # Пустая строка с пробелами
        filtered = get_vacancies_by_salary(sample_vacancies, "   ")
        assert len(filtered) == 3

    def test_sort_vacancies(self, sample_vacancies):
        """Тест сортировки вакансий по зарплате"""
        sorted_list = sort_vacancies(sample_vacancies)

        # Проверяем порядок по убыванию зарплаты
        assert sorted_list[0].title == "Senior Python"  # 225000
        assert sorted_list[1].title == "Java Developer"  # 150000
        assert sorted_list[2].title == "Python Developer"  # 125000
        assert sorted_list[3].title == "Intern"  # 0

    def test_get_top_vacancies(self, sample_vacancies):
        """Тест получения топ N вакансий"""
        # Сначала отсортируем вакансии
        sorted_vacancies = sort_vacancies(sample_vacancies)
        top_2 = get_top_vacancies(sorted_vacancies, 2)

        assert len(top_2) == 2
        assert top_2[0].title == "Senior Python"
        assert top_2[1].title == "Java Developer"

    def test_get_top_vacancies_more_than_available(self, sample_vacancies):
        """Тест получения большего количества, чем есть"""
        top_10 = get_top_vacancies(sample_vacancies, 10)
        assert len(top_10) == 4

    def test_get_top_vacancies_zero(self, sample_vacancies):
        """Тест получения 0 вакансий"""
        top_0 = get_top_vacancies(sample_vacancies, 0)
        assert len(top_0) == 0

    def test_get_top_vacancies_negative(self, sample_vacancies):
        """Тест получения отрицательного количества вакансий"""
        top_negative = get_top_vacancies(sample_vacancies, -5)
        assert len(top_negative) == 0

    def test_print_vacancies_empty_list(self, capsys):
        """Тест вывода пустого списка вакансий"""
        print_vacancies([])
        captured = capsys.readouterr()
        assert "Вакансии не найдены" in captured.out

    def test_print_vacancies_with_data(self, sample_vacancies, capsys):
        """Тест вывода списка вакансий"""
        print_vacancies(sample_vacancies[:2])  # Только первые две
        captured = capsys.readouterr()

        assert "Python Developer" in captured.out
        assert "Java Developer" in captured.out
        assert "Intern" not in captured.out
