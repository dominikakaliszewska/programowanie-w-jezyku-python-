def add_numbers(numbers):
    result = []
    for number in numbers:
        result.append(number * 2)
    return result

numbers_2 = add_numbers([1, 2, 3, 4, 5])
print(numbers_2)

def add_numbers(numbers):
    return [number * 2 for number in numbers]
numbers_2 = add_numbers([2, 4, 6, 8])
print(numbers_2)
