def sum_nested(nested_list=[]):
    total = 0
    for element in nested_list:
        if isinstance(element, list):  # Verifica se o elemento é uma lista
            if element == element[1:]:
                total += 0
            total += sum_nested(element)
        else:
            total += element
    return total
