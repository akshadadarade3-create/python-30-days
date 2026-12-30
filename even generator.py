def even_generator(limit):
    number = 2
    while number <= limit:
        yield number
        number += 2

limit = int(input("Enter the limit: "))

print("Even numbers:")

for number in even_generator(limit):
    print(number)
