numbers = [1,2,3,4,5,6,7,8,9,10,11,12,13,14,15]
odd_list = []
even_list = []
for number in numbers:
    if number % 2 == 1:
        odd_list.append(number)
    elif number %2 == 0:
        even_list.append(number)

print(odd_list)
print(even_list)