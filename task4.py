import datetime

def get_upcoming_birthdays(users):
    congratulations_list = []
    today = datetime.date.today()
    current_year = today.year

    for user in users:
        try:
            # Конвертуємо дату народження в формат datetime
            birthday = datetime.datetime.strptime(user["birthday"], "%Y.%m.%d").date()
            
            # Перевіряємо, чи дата народження в майбутньому
            if birthday > today:
                print(f"Дата народження користувача {user['name']} знаходиться в майбутньому!")
                continue  # Пропускаємо цього користувача, оскільки він ще не народився

            # Якщо дата народження вже була в поточному році, використовуємо наступний рік
            birthday_this_year = birthday.replace(year=current_year)
            if birthday_this_year < today:
                birthday_this_year = birthday_this_year.replace(year=current_year + 1)

        except ValueError:
            # Якщо дата невалідна (наприклад, неправильний день або місяць)
            print(f"Невірна дата народження для користувача {user['name']}!")
            continue  # Пропускаємо цього користувача

        # Перевіряємо, чи дата народження потрапляє в наступні 7 днів
        seven_days_later = today + datetime.timedelta(days=7)
        if today <= birthday_this_year <= seven_days_later:
            # Якщо день народження в наступні 7 днів, перевіряємо вихідний день
            if birthday_this_year.weekday() == 5:  # субота
                congratulation_date = birthday_this_year + datetime.timedelta(days=2)
            elif birthday_this_year.weekday() == 6:  # неділя
                congratulation_date = birthday_this_year + datetime.timedelta(days=1)
            else:
                congratulation_date = birthday_this_year

            # Додаємо користувача до списку привітань
            congratulations_list.append({
                "name": user["name"],
                "congratulation_date": congratulation_date.strftime("%Y.%m.%d")
            })

    return congratulations_list


users = [
    {"name": "Jane Smith 1990.01.27", "birthday": "1990.01.27"},
    {"name": "John Smith 1991.10.11", "birthday": "1991.10.11"},
    {"name": "Jane Doe 0001.10.09", "birthday": "0001.10.09"},  
    {"name": "Jack Jones 2026.10.10", "birthday": "2026.10.10"},  
    {"name": "Jacky Jones 2025.13.10", "birthday": "2025.13.10"}  
]

upcoming_birthdays = get_upcoming_birthdays(users)
print("Список привітань на цьому тижні:", upcoming_birthdays)