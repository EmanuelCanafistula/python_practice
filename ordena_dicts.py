def dictionary_sorter(data_dict):
    # Use sorted() para ordenar as chaves do dicionário pelos seus valores
    # Dica: data_dict.get(key) retorna o valor armazenado sob key
    # Dica: use o parâmetro 'key' de sorted() para ordenar por valor

    # Escreva o código aqui
    organize_dict = sorted(data_dict, key=data_dict.get)
    new_dict = set()
    if data_dict == {}:
        return data_dict
    else:
        for element in organize_dict:
            if new_dict == set():
                new_dict = {element: data_dict[element]}
            else:
                new_dict[element] = data_dict[element]
    

    return new_dict

print(dictionary_sorter({}))
