import psycopg2

from config.settings import DB_CONFIG


class DBManager:
    def __init__(self) -> None:
        self.conn = psycopg2.connect(**DB_CONFIG)

    def get_companies_and_vacancies_count(self):
        with self.conn.cursor() as cur:
            cur.execute(
                """
                SELECT c.name, COUNT(v.vacancy_id)
                FROM company c
                LEFT JOIN vacancy v ON c.company_id = v.company_id
                GROUP BY c.name;
            """
            )
            return cur.fetchall()

    def get_all_vacancies(self):
        with self.conn.cursor() as cur:
            cur.execute(
                """
                SELECT c.name, v.name, v.salary_from, v.salary_to, v.url
                FROM vacancy v
                JOIN company c ON v.company_id = c.company_id;
            """
            )
            return cur.fetchall()

    def get_avg_salary(self):
        with self.conn.cursor() as cur:
            cur.execute(
                "SELECT AVG((salary_from + salary_to)/2) FROM vacancy WHERE salary_from IS NOT NULL AND salary_to IS NOT NULL;"
            )
            return cur.fetchone()[0]

    def get_vacancies_with_higher_salary(self):
        with self.conn.cursor() as cur:
            cur.execute(
                """
                SELECT v.name, c.name, v.salary_from, v.salary_to, v.url
                FROM vacancy v
                JOIN company c ON v.company_id = c.company_id
                WHERE (salary_from + salary_to)/2 > (SELECT AVG((salary_from + salary_to)/2) FROM vacancy WHERE salary_from IS NOT NULL AND salary_to IS NOT NULL);
            """
            )
            return cur.fetchall()

    def get_vacancies_with_keyword(self, keyword: str):
        with self.conn.cursor() as cur:
            cur.execute(
                """
                SELECT v.name, c.name, v.salary_from, v.salary_to, v.url
                FROM vacancy v
                JOIN company c ON v.company_id = c.company_id
                WHERE v.name ILIKE %s;
            """,
                (f"%{keyword}%",),
            )
            return cur.fetchall()
