"""import datetime as dt

year = int(input("Enter the year : "))
month = int(input("Enter the month : "))
day = int(input("Enter the day : "))

current_day = dt.datetime.now()
diff = dt.datetime(2025,6,22)
birth_diff = current_day - diff
print(birth_diff)
"""
"""import datetime as dt
from dateutil.relativedelta import relativedelta

print("Enter today's date")
date = int(input("Enter date : "))
month = int(input("Enter month : "))
year = int(input("Enter year :"))

print("Enter birth date")
date2 = int(input("Enter date : "))
month2 = int(input("Enter month : "))
year2 = int(input("Enter year :"))

# Create datetime objects
today_date = dt.datetime(year, month, date)
birth_date = dt.datetime(year2, month2, date2)

# Calculate age using relativedelta
age = relativedelta(today_date, birth_date)

print(f"Your age is {age.years} years and {age.months} months.")
"""