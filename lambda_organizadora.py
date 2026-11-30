def sort_tuples(data):
    # Escreva o código aqui
    tupla_ordenada = sorted(data, key=lambda x: (x[1], x[0]))
    return tupla_ordenada

print(sort_tuples([("Alice", 25), ("Bob", 30), ("Charlie", 20)]))
