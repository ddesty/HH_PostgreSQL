from src.api.hh_api import HeadHunterAPI
from src.database.db_creator import DBCreator
from src.database.db_manager import DBManager
from config.config import DB_NAME, EMPLOYERS_IDS


def main():
    # Создание базы данных и таблиц
    db_creator = DBCreator()
    db_creator.create_database(DB_NAME)
    db_creator.create_tables()
    db_creator.close()

    # Получение данных с hh.ru
    hh_api = HeadHunterAPI()
    employers = hh_api.get_employers_data(EMPLOYERS_IDS)

    # Заполнение базы данных
    db_manager = DBManager(DB_NAME)

    # Вставка данных о работодателях
    for employer in employers:
        db_manager.cur.execute(
            "INSERT INTO employers VALUES (%s, %s, %s, %s) ON CONFLICT (id) DO NOTHING",
            (employer.id, employer.name, employer.url, employer.description)
        )

        # Вставка вакансий
        for vacancy in employer.vacancies:
            db_manager.cur.execute(
                """INSERT INTO vacancies 
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s) 
                ON CONFLICT (id) DO NOTHING""",
                (vacancy.id, vacancy.name, vacancy.salary_from,
                 vacancy.salary_to, vacancy.currency, vacancy.url,
                 vacancy.employer_id, vacancy.description)
            )

    db_manager.conn.commit()

    # Взаимодействие с пользователем
    while True:
        print("\nВыберите действие:")
        print("1. Получить список компаний и количество вакансий")
        print("2. Получить список всех вакансий")
        print("3. Получить среднюю зарплату по вакансиям")
        print("4. Получить список вакансий с зарплатой выше средней")
        print("5. Поиск вакансий по ключевому слову")
        print("0. Выход")

        choice = input("> ")

        if choice == "1":
            companies = db_manager.get_companies_and_vacancies_count()
            for company in companies:
                print(f"{company['company']}: {company['vacancies_count']} вакансий")

        elif choice == "2":
            vacancies = db_manager.get_all_vacancies()
            for vacancy in vacancies:
                print(f"{vacancy['company']}: {vacancy['vacancy']}")
                print(f"Зарплата: {vacancy['salary']}")
                print(f"Ссылка: {vacancy['url']}\n")

        elif choice == "3":
            avg_salary = db_manager.get_avg_salary()
            print(f"Средняя зарплата: {avg_salary}")

        elif choice == "4":
            vacancies = db_manager.get_vacancies_with_higher_salary()
            for vacancy in vacancies:
                print(f"{vacancy['company']}: {vacancy['vacancy']}")
                print(f"Зарплата: {vacancy['salary']}")
                print(f"Ссылка: {vacancy['url']}\n")

        elif choice == "5":
            keyword = input("Введите ключевое слово для поиска: ")
            vacancies = db_manager.get_vacancies_with_keyword(keyword)
            for vacancy in vacancies:
                print(f"{vacancy['company']}: {vacancy['vacancy']}")
                print(f"Зарплата: {vacancy['salary']}")
                print(f"Ссылка: {vacancy['url']}\n")

        elif choice == "0":
            break

    db_manager.close()


if __name__ == "__main__":
    main()
