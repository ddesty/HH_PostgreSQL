import psycopg2

from config.settings import DB_CONFIG
from hh_api.client import HHApi


def save_companies(companies_data: list[dict]) -> None:
    """Сохраняет список компаний в БД"""
    conn = psycopg2.connect(**DB_CONFIG)
    cur = conn.cursor()

    for company in companies_data:
        cur.execute(
            """
            INSERT INTO company (name, hh_id)
            VALUES (%s, %s)
            ON CONFLICT (hh_id) DO NOTHING;
        """,
            (company["name"], company["id"]),
        )

    conn.commit()
    cur.close()
    conn.close()


def save_vacancies(vacancies_data: list[dict], employer_id: int) -> None:
    """Сохраняет вакансии компании в БД"""
    conn = psycopg2.connect(**DB_CONFIG)
    cur = conn.cursor()

    cur.execute("SELECT company_id FROM company WHERE hh_id = %s;", (employer_id,))
    company_row = cur.fetchone()
    if not company_row:
        return
    company_id = company_row[0]

    for v in vacancies_data:
        salary_from = v.get("salary", {}).get("from") if v.get("salary") else None
        salary_to = v.get("salary", {}).get("to") if v.get("salary") else None
        cur.execute(
            """
            INSERT INTO vacancy (name, salary_from, salary_to, url, company_id)
            VALUES (%s, %s, %s, %s, %s)
            ON CONFLICT DO NOTHING;
        """,
            (v["name"], salary_from, salary_to, v["alternate_url"], company_id),
        )

    conn.commit()
    cur.close()
    conn.close()


def load_data(employer_ids: list[int]) -> None:
    """Загружает компании и их вакансии в БД"""
    api = HHApi()

    companies = api.get_employers(employer_ids)
    save_companies(companies)

    for eid in employer_ids:
        vacancies = api.get_vacancies(eid)
        save_vacancies(vacancies, eid)
