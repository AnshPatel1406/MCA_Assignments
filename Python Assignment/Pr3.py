from datetime import date

today = date.today()
birthdate = date(2004, 6, 14)

days_today = today.year * 360 + today.month * 30 + today.day
days_birth = birthdate.year * 360 + birthdate.month * 30 + birthdate.day

diff_days = days_today - days_birth


years = diff_days // 360
months = (diff_days % 360) // 30
days = (diff_days % 360) % 30

print("Your age is:", years, "years,", months, "months and", days, "days")
