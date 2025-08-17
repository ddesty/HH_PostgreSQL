from db.create_db import create_database
from db.create_db import create_tables
from db.db_manager import DBManager
from services.data_loader import load_data

# список компаний для загрузки (их hh_id)
COMPANIES = [
    1740,  # Яндекс
    3529,  # Сбер
    78638,  # Тинькофф
    4181,  # Газпром нефть
    1122462,  # VK
    941555,  # Ozon
    3776,  # Ростелеком
    84585,  # Альфа-Банк
    39305,  # МТС
    15478,  # Лаборатория Касперского
]


def main() -> None:
    print("Создание базы данных и таблиц...")
    create_database()
    create_tables()

    print("Загрузка данных с hh.ru...")
    load_data(COMPANIES)

    db = DBManager()

    print("\n=== Компании и количество вакансий ===")
    for name, count in db.get_companies_and_vacancies_count():
        print(f"{name}: {count}")

    print("\n=== Все вакансии ===")
    for row in db.get_all_vacancies()[:10]:  # первые 10 для примера
        print(row)

    avg_salary = db.get_avg_salary()
    print(f"\nСредняя зарплата по вакансиям: {avg_salary:.2f}")

    print("\n=== Вакансии с зарплатой выше средней ===")
    for row in db.get_vacancies_with_higher_salary()[:10]:
        print(row)

    print("\n=== Вакансии по ключевому слову 'Python' ===")
    for row in db.get_vacancies_with_keyword("Python")[:10]:
        print(row)


if __name__ == "__main__":
    main()
