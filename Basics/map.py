nums = list(range(1,21))

def even (num):
    if num % 2 == 0:
        return num * 2
    else:
        return

even_numbers = list(filter(lambda x : x % 2 == 0, nums))

print(even_numbers)

squared_numbers = list(map(lambda x: x ** 2, nums))

print(squared_numbers)
