from typing import List
from src.vacancy import Vacancy


def filter_vacancies(vacancies: List[Vacancy], filter_words: List[str]) -> List[Vacancy]:
    """Фильтровать вакансии по ключевым словам"""
    if not filter_words:
        return vacancies

    filtered = []
    for vacancy in vacancies:
        vacancy_text = f"{vacancy.title} {vacancy.description} {vacancy.requirements}".lower()
        if any(word.lower() in vacancy_text for word in filter_words if word.strip()):
            filtered.append(vacancy)

    return filtered


def get_vacancies_by_salary(vacancies: List[Vacancy], salary_range: str) -> List[Vacancy]:
    """Получить вакансии по диапазону зарплат"""
    if not salary_range or not salary_range.strip():
        # Если диапазон не указан, возвращаем все вакансии с указанной зарплатой
        return [v for v in vacancies if v.has_salary]

    try:
        # Ожидаемый формат: "100000-150000" или "100000 - 150000"
        range_parts = salary_range.replace(' ', '').split('-')
        if len(range_parts) != 2:
            print("Неверный формат диапазона зарплат. Используйте формат: '100000-150000'")
            return [v for v in vacancies if v.has_salary]

        min_salary = int(range_parts[0])
        max_salary = int(range_parts[1])

        if min_salary > max_salary:
            print("Минимальная зарплата не может быть больше максимальной")
            return [v for v in vacancies if v.has_salary]

        filtered = []
        for vacancy in vacancies:
            # Пропускаем вакансии без указания зарплаты
            if not vacancy.has_salary:
                continue

            avg_salary = vacancy.avg_salary
            if min_salary <= avg_salary <= max_salary:
                filtered.append(vacancy)

        return filtered
    except (ValueError, IndexError):
        print("Неверный формат диапазона зарплат. Используйте формат: '100000-150000'")
        return [v for v in vacancies if v.has_salary]


def sort_vacancies(vacancies: List[Vacancy]) -> List[Vacancy]:
    """Отсортировать вакансии по убыванию зарплаты"""
    return sorted(vacancies, key=lambda x: x.avg_salary, reverse=True)


def get_top_vacancies(vacancies: List[Vacancy], top_n: int) -> List[Vacancy]:
    """Получить топ N вакансий"""
    return vacancies[:top_n] if top_n > 0 else []


def print_vacancies(vacancies: List[Vacancy]) -> None:
    """Вывести вакансии в удобочитаемом формате"""
    if not vacancies:
        print("Вакансии не найдены.")
        return

    for i, vacancy in enumerate(vacancies, 1):
        print(f"\n{'=' * 50}")
        print(f"Вакансия #{i}")
        print(f"{'=' * 50}")
        print(vacancy)
