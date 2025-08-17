import requests


class HHApi:
    BASE_URL = "https://api.hh.ru"

    @staticmethod
    def get_employers(employer_ids: list[int]) -> list[dict]:
        """Получает данные о работодателях"""
        companies = []
        for eid in employer_ids:
            resp = requests.get(f"{HHApi.BASE_URL}/employers/{eid}")
            if resp.status_code == 200:
                companies.append(resp.json())
        return companies

    @staticmethod
    def get_vacancies(employer_id: int) -> list[dict]:
        """Получает вакансии компании"""
        vacancies = []
        page = 0
        while True:
            resp = requests.get(
                f"{HHApi.BASE_URL}/vacancies", params={"employer_id": employer_id, "page": page, "per_page": 100}
            )
            data = resp.json()
            vacancies.extend(data.get("items", []))
            if page >= data.get("pages", 0) - 1:
                break
            page += 1
        return vacancies
