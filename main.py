from src.api import HeadHunterAPI
from src.vacancy import Vacancy
from src.file_handler import JSONSaver
from src.utils import filter_vacancies, get_vacancies_by_salary, sort_vacancies, get_top_vacancies, print_vacancies


def user_interaction():
    """Функция для взаимодействия с пользователем"""
    print("Добро пожаловать в систему анализа вакансий!")
    print("=" * 50)

    # Инициализация компонентов
    hh_api = HeadHunterAPI()
    json_saver = JSONSaver()

    # Получение данных от пользователя
    search_query = input("Введите поисковый запрос (например: Python разработчик): ").strip()
    if not search_query:
        print("Поисковый запрос не может быть пустым.")
        return

    try:
        top_n = int(input("Введите количество вакансий для вывода в топ N: "))
        if top_n <= 0:
            print("Количество вакансий должно быть положительным числом.")
            return
    except ValueError:
        print("Пожалуйста, введите целое число.")
        return

    filter_words_input = input("Введите ключевые слова для фильтрации вакансий (через пробел): ").strip()
    filter_words = filter_words_input.split() if filter_words_input else []

    salary_range = input("Введите диапазон зарплат (например: 100000-150000): ").strip()

    print("\nПолучаем вакансии с hh.ru...")

    # Получение вакансий с API
    try:
        hh_vacancies_data = hh_api.get_vacancies(search_query)
        vacancies_list = Vacancy.cast_to_object_list(hh_vacancies_data)

        if not vacancies_list:
            print("По вашему запросу вакансии не найдены.")
            return

        print(f"Найдено {len(vacancies_list)} вакансий.")

        # Сохранение в файл
        json_saver.add_vacancies(vacancies_list)
        print("Вакансии сохранены в файл.")

        # Фильтрация и сортировка
        filtered_vacancies = filter_vacancies(vacancies_list, filter_words)
        ranged_vacancies = get_vacancies_by_salary(filtered_vacancies, salary_range)
        sorted_vacancies = sort_vacancies(ranged_vacancies)
        top_vacancies = get_top_vacancies(sorted_vacancies, top_n)

        # Вывод результатов
        print(f"\nРезультаты поиска (топ {top_n} вакансий):")
        print("=" * 50)
        print_vacancies(top_vacancies)

        # Дополнительная статистика
        print("\nСтатистика:")
        print(f"- Всего найдено: {len(vacancies_list)}")
        print(f"- После фильтрации по ключевым словам: {len(filtered_vacancies)}")
        print(f"- После фильтрации по зарплате: {len(ranged_vacancies)}")

    except Exception as e:
        print(f"Произошла ошибка: {e}")


def additional_features():
    """Дополнительные возможности"""
    json_saver = JSONSaver()

    while True:
        print("\nДополнительные возможности:")
        print("1. Показать все сохраненные вакансии")
        print("2. Поиск по ключевым словам в сохраненных вакансиях")
        print("3. Очистить файл с вакансиями")
        print("4. Выйти")

        choice = input("Выберите опцию (1-4): ").strip()

        if choice == '1':
            vacancies = json_saver.get_vacancies()
            print_vacancies(vacancies)

        elif choice == '2':
            keyword = input("Введите ключевое слово для поиска: ").strip()
            vacancies = json_saver.get_vacancies()
            filtered = [v for v in vacancies if keyword.lower() in f"{v.title} {v.description}".lower()]
            print_vacancies(filtered)

        elif choice == '3':
            confirm = input("Вы уверены, что хотите очистить файл? (y/n): ").strip().lower()
            if confirm == 'y':
                json_saver.clear_file()
                print("Файл очищен.")

        elif choice == '4':
            break

        else:
            print("Неверный выбор. Попробуйте снова.")


if __name__ == "__main__":
    user_interaction()

    # Предложить дополнительные возможности
    additional = input("\nХотите использовать дополнительные возможности? (y/n): ").strip().lower()
    if additional == 'y':
        additional_features()

    print("\nСпасибо за использование системы анализа вакансий!")
