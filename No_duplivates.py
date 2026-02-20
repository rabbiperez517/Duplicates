# removes duplicates from a list using a given list

numbers = [1, 1, 2, 2, 2, 3, 4, 4, 4, 5, 2, 3, 4]
numbers2 = []

for number in numbers:
    if number not in numbers2:
        numbers2.append(number)
print(numbers2)