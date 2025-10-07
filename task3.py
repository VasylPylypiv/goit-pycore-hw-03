import re
def normalize_phone(phone_number):
    pattern = r"[()\-\s\\t\\n\.]" # Задаємо шаблон для очищення номера від зайвих символів
    replacement = ""
    modified_number = re.sub(pattern, replacement, phone_number) # Очищуємо номер
    if modified_number.startswith("380"): # Перевіряємо чи номер починається з 380
        modified_number = "+" + modified_number # Додаємо + до номеру
    elif modified_number.startswith("0"): # Перевіряємо чи номер починається з 0
        modified_number = "+38" + modified_number # Додаємо +38 до номеру
    return modified_number

raw_numbers = [
    "067\\t123 4567",
    "(095) 234-5678\\n",
    "+380 44 123 4567.  ",
    "380501234  5   6   7",
    "    +38(050)123-32-34",
    "     0503451234",
    "(050)8889900",
    "38050-111-22-22",
    "38050 111 22 11   ",
]

sanitized_numbers = [normalize_phone(num) for num in raw_numbers]
print("Нормалізовані номери телефонів для SMS-розсилки:", sanitized_numbers)