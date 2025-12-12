def print_numbers(numbers):
    for number in numbers:
        if number % 2 == 0:
            print(number)

number_list=list(range(10))
print_numbers(number_list)
