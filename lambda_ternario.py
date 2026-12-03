def process_numbers(numbers):
    # Escreva seu código abaixo
    processed_numbers = filter(lambda x: x > 0, numbers)
    processed_numbers = map(lambda n: n * 2 if n % 2 == 0 else n * 3, processed_numbers)

    return list(processed_numbers)

print(process_numbers([-4, 0, 5, 2, 8, -3, 7]))
