# Entradas iniciais
numbers = [5, 3, 8, 1, 2]
words = ["elephant", "cat", "dolphin", "bee"]

# Tarefa 1: Ordene os números em ordem crescente
# Tarefa 2: Ordene os números em ordem decrescente
# Tarefa 3: Ordene as palavras alfabeticamente
# Tarefa 4: Ordene as palavras por comprimento

# Substitua 'None' pelo seu código para cada tarefa
ascending_numbers = sorted(numbers)
descending_numbers = sorted(numbers, reverse=True)
alphabetical_words = sorted(words)
length_sorted_words = sorted(words, key=len)

# Imprima os resultados
print("Ascending:", ascending_numbers)
print("Descending:", descending_numbers)
print("Alphabetical:", alphabetical_words)
print("By Length:", length_sorted_words)
