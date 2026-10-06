# 1. Чтение данных из файла в список
data = []
with open('pr5_1.txt', 'r') as F:
    for line in F:
        # Убираем пробелы и переносы строк, проверяем, что строка не пустая
        line = line.strip()
        if line:
            data.append(int(line))

# 2. Фильтрация чисел по условиям задания
valid_numbers = []

for x in data:
    # Условие 1: число оканчивается на 5 или 7
    ends_correctly = (x % 10 == 5) or (x % 10 == 7)
    
    # Условие 2: число НЕ делится на 9
    not_div_by_9 = (x % 9 != 0)
    
    # Условие 3: число НЕ делится на 11
    not_div_by_11 = (x % 11 != 0)
    
    # Если все условия выполняются одновременно, добавляем число в новый список
    if ends_correctly and not_div_by_9 and not_div_by_11:
        valid_numbers.append(x)

# 3. Нахождение требуемых величин
count = len(valid_numbers)          # Количество таких чисел
min_val = min(valid_numbers)        # Минимальное из них
max_val = max(valid_numbers)        # Максимальное из них
sum_min_max = min_val + max_val     # Сумма минимального и максимального

# 4. Вывод ответа (сначала количество, затем сумма)
print(f"Количество таких чисел: {count}")
print(f"Сумма минимального и максимального: {sum_min_max}")

# Если система проверки требует вывести просто два числа через пробел, 
# можно использовать эту строку:
# print(count, sum_min_max)