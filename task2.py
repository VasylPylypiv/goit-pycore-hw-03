import random

def get_numbers_ticket(min, max, quantity):
    if min >= 1 and max <= 1000: # Перевіряємо що min не менше одиниці і max не більше тисячі
        if min <= quantity <= max: # Перевіряємо що quantity знаходиться в межах min i max
            if quantity > (max - min + 1): # Перевіряємо що кількість чисел які треба згенерувати не 
                                           # більша за кількість унікальних чисел в заданому діапазоні
                print("Неможливо вибрати таку кількість чисел, бо їх менше в заданому діапазоні.")
                return []  # Повертаємо порожній список, якщо кількість чисел не можна вибрати
            unique_numbers = set() # Ініціалізуємо порожню множину
            while len(unique_numbers) < quantity:
                unique_numbers.add(random.randint(min, max)) # В циклі додаємо рандомні числа в множину
            sorted_unique_numbers = sorted(list(unique_numbers)) # Сортуємо нашу множину
            print(sorted_unique_numbers) # Для наочності вивиодимо числа
            return sorted_unique_numbers
        else:
            print("Кількість чисел не в межах від min до max")
    else:
        print("Неправильні межі min або max")
    return []

lottery_numbers = get_numbers_ticket(0, 49, 6)
lottery_numbers = get_numbers_ticket(1, 49, 6)
lottery_numbers = get_numbers_ticket(1, 1000, 1)
lottery_numbers = get_numbers_ticket(1, 1000, 1000)
lottery_numbers = get_numbers_ticket(1, 4009, 6)
lottery_numbers = get_numbers_ticket(500, 900, 800)
