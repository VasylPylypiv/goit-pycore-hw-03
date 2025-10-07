import datetime

def get_days_from_today(date):
   try:
       # Перетворюємо дату з рядка, в обʼєкт datetime 
       date_entered = datetime.datetime.strptime(date, "%Y-%m-%d").date()
   except ValueError:
       print("Неправильний формат дати. Введіть дату у форматі 'РРРР-ММ-ДД'.")
       return None
   # Приводимо обидві дати до цілих днів, і обчислюємо різницю між ними   
   days_since = date_entered.toordinal() - datetime.date.today().toordinal()
   print(f"Між вказанами датами {days_since} дні(в)")
   return days_since


get_days_from_today("2025-10-07")
get_days_from_today("0001-01-01")  
get_days_from_today("2045-05-19") 