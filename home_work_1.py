from datetime import datetime

def get_days_from_today(date):
    try:
        parsed_date = datetime.strptime(date, '%Y-%m-%d')
        current_date = datetime.today()
        parsed_date_only = parsed_date.date()
        current_date_only = current_date.date()
        delta = current_date_only - parsed_date_only
        return delta.days
    except ValueError:
        return "Неправильний формат дати. Використовуйте формат 'РРРР-ММ-ДД'"

if __name__ == "__main__":
    print(f"Днів з 2020-10-09: {get_days_from_today('2020-10-09')}")
    print(f"Днів з 2027-10-09: {get_days_from_today('2027-10-09')}")
    print(f"Тест помилки: {get_days_from_today('2025/10/09')}")