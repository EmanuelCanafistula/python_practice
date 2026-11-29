def elements_of_freedom(elements):
    # Sua solução aqui
    
    # Passo 1: Filtrar elementos com comprimento >= 5
    # Passo 2: Converter elementos filtrados para maiúsculas
    nova_lista = [element.upper() for element in elements if len(element) >= 5]
    # Passo 3: Criar uma lista de elementos únicos
    filtra_lista = []
    for element in nova_lista:
        if element not in filtra_lista:
            filtra_lista.append(element)
    # Passo 4: Retornar o resultado final
    return filtra_lista

print(elements_of_freedom(["apple", "banana", "cherry", "date", "apple", "banana", "grape", "fig"]))
