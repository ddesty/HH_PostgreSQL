import psycopg2

from config.settings import DB_CONFIG


def create_database(db_name: str = "hh_vacancies") -> None:
    """Создаёт новую БД"""
    conn = psycopg2.connect(
        dbname="postgres", user=DB_CONFIG["user"], password=DB_CONFIG["password"], host=DB_CONFIG["host"]
    )
    conn.autocommit = True
    cur = conn.cursor()
    cur.execute(f"DROP DATABASE IF EXISTS {db_name}")
    cur.execute(f"CREATE DATABASE {db_name}")
    cur.close()
    conn.close()


def create_tables() -> None:
    """Создаёт таблицы company и vacancy"""
    conn = psycopg2.connect(**DB_CONFIG)
    cur = conn.cursor()

    cur.execute(
        """
        CREATE TABLE IF NOT EXISTS company (
            company_id SERIAL PRIMARY KEY,
            name VARCHAR(255) NOT NULL,
            hh_id INT UNIQUE NOT NULL
        );
    """
    )

    cur.execute(
        """
        CREATE TABLE IF NOT EXISTS vacancy (
            vacancy_id SERIAL PRIMARY KEY,
            name VARCHAR(255) NOT NULL,
            salary_from INT,
            salary_to INT,
            url TEXT NOT NULL,
            company_id INT REFERENCES company(company_id) ON DELETE CASCADE
        );
    """
    )

    conn.commit()
    cur.close()
    conn.close()
