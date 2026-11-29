lista = [[10, 20, 30], [1, 2, 3], [5, 50, 5], [0, 3, 6, 9]]

def house_of_lists(list_of_lists):
    # Escreva o código aqui
    if list_of_lists == []:
        return list_of_lists
    else:
        return [n for l in list_of_lists for n in l if (sum(l) <= 50 and n < 5)]

print(house_of_lists(lista))
