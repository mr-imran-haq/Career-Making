from datetime import date
import calendar

birth_date = date.fromisoformat(input("Enter your birth date (YYYY-MM-DD): "))
today = date.today()

age = today.year - birth_date.year
month = today.month - birth_date.month
day = today.day - birth_date.day

if day < 0:
    month -= 1

    previous_month = today.month - 1

    if previous_month == 0:
        previous_month = 12
        previous_year = today.year - 1
    else:
        previous_year = today.year

    days_in_previous_month = calendar.monthrange(previous_year, previous_month)[1]

    day += days_in_previous_month

if month < 0:
    age -= 1
    month += 12

print(f"Age: {age} years, {month} months, {day} days")