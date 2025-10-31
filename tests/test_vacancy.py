import pytest
from src.vacancy import Vacancy


class TestVacancy:
    """Тесты для класса Vacancy"""

    @pytest.fixture
    def sample_vacancy(self):
        return Vacancy(
            title="Python Developer",
            url="https://hh.ru/vacancy/123",
            salary_from=100000,
            salary_to=150000,
            currency="RUR",
            description="Python development",
            requirements="3+ years experience",
            experience="1-3 years",
            employer="Test Company"
        )

    @pytest.fixture
    def vacancy_no_salary(self):
        return Vacancy(
            title="Intern",
            url="https://hh.ru/vacancy/125",
            description="Intern position"
        )

    def test_creation(self, sample_vacancy):
        """Тест создания вакансии"""
        assert sample_vacancy.title == "Python Developer"
        assert sample_vacancy.salary_from == 100000
        assert sample_vacancy.salary_to == 150000
        assert sample_vacancy.currency == "RUR"
        assert sample_vacancy.employer == "Test Company"

    def test_creation_no_salary(self, vacancy_no_salary):
        """Тест создания вакансии без зарплаты"""
        assert vacancy_no_salary.salary_from == 0
        assert vacancy_no_salary.salary_to == 0
        assert vacancy_no_salary.avg_salary == 0
        assert not vacancy_no_salary.has_salary

    def test_avg_salary_calculation(self, sample_vacancy):
        """Тест расчета средней зарплаты"""
        assert sample_vacancy.avg_salary == 125000

        # Тест только с salary_from
        vacancy_from_only = Vacancy("Test", "url", salary_from=100000)
        assert vacancy_from_only.avg_salary == 100000

        # Тест только с salary_to
        vacancy_to_only = Vacancy("Test", "url", salary_to=150000)
        assert vacancy_to_only.avg_salary == 150000

    def test_has_salary_property(self, sample_vacancy, vacancy_no_salary):
        """Тест свойства has_salary"""
        assert sample_vacancy.has_salary is True
        assert vacancy_no_salary.has_salary is False

    def test_comparison_operators(self, sample_vacancy):
        """Тест операторов сравнения"""
        higher_salary_vacancy = Vacancy("Senior", "url", salary_from=200000, salary_to=250000)
        lower_salary_vacancy = Vacancy("Junior", "url", salary_from=50000, salary_to=70000)

        assert sample_vacancy < higher_salary_vacancy
        assert sample_vacancy > lower_salary_vacancy
        assert sample_vacancy <= higher_salary_vacancy
        assert sample_vacancy >= lower_salary_vacancy

        # Сравнение с самой собой
        assert sample_vacancy == sample_vacancy

    def test_to_dict_method(self, sample_vacancy):
        """Тест преобразования в словарь"""
        vacancy_dict = sample_vacancy.to_dict()

        assert vacancy_dict['title'] == "Python Developer"
        assert vacancy_dict['salary_from'] == 100000
        assert vacancy_dict['salary_to'] == 150000
        assert vacancy_dict['employer'] == "Test Company"
        assert 'description' in vacancy_dict

    def test_from_dict_method(self):
        """Тест создания из словаря"""
        data = {
            'title': 'Test Vacancy',
            'url': 'https://test.com',
            'salary_from': 50000,
            'salary_to': 70000,
            'currency': 'RUR',
            'description': 'Test description',
            'requirements': 'Test requirements',
            'experience': 'No experience',
            'employer': 'Test Employer'
        }
        vacancy = Vacancy.from_dict(data)

        assert vacancy.title == 'Test Vacancy'
        assert vacancy.salary_from == 50000
        assert vacancy.employer == 'Test Employer'

    def test_str_representation(self, sample_vacancy):
        """Тест строкового представления"""
        str_repr = str(sample_vacancy)

        assert "Python Developer" in str_repr
        assert "Test Company" in str_repr
        assert "https://hh.ru/vacancy/123" in str_repr

    def test_repr_representation(self, sample_vacancy):
        """Тест repr представления"""
        repr_str = repr(sample_vacancy)

        assert "Vacancy" in repr_str
        assert "Python Developer" in repr_str

    def test_cast_to_object_list(self):
        """Тест преобразования JSON данных в список объектов"""
        vacancies_data = [
            {
                "name": "Python Developer",
                "alternate_url": "https://hh.ru/vacancy/123",
                "salary": {"from": 100000, "to": 150000, "currency": "RUR"},
                "snippet": {"requirement": "Python experience", "responsibility": "Development"},
                "experience": {"name": "1-3 years"},
                "employer": {"name": "Test Company"}
            },
            {
                "name": "Java Developer",
                "alternate_url": "https://hh.ru/vacancy/124",
                "salary": None,  # Вакансия без зарплаты
                "snippet": {"requirement": "Java experience", "responsibility": ""},
                "experience": {"name": "3-6 years"},
                "employer": {"name": "Another Company"}
            }
        ]

        vacancies = Vacancy.cast_to_object_list(vacancies_data)

        assert len(vacancies) == 2
        assert isinstance(vacancies[0], Vacancy)
        assert isinstance(vacancies[1], Vacancy)
        assert vacancies[0].title == "Python Developer"
        assert vacancies[1].title == "Java Developer"

    def test_validation_methods(self):
        """Тест методов валидации"""
        # Тест с невалидным title
        vacancy = Vacancy("", "https://valid.url")
        assert vacancy.title == "Название не указано"

        # Тест с невалидным URL
        vacancy = Vacancy("Valid Title", "invalid-url")
        assert vacancy.url == "URL не указан или невалиден"

        # Тест с отрицательной зарплатой
        vacancy = Vacancy("Title", "https://valid.url", salary_from=-1000)
        assert vacancy.salary_from == 0

    def test_slots_usage(self):
        """Тест использования __slots__"""
        vacancy = Vacancy("Test", "url")
        assert hasattr(vacancy, '__slots__')
        assert '_title' in vacancy.__slots__
