# Minha primeira versão da sequência de Fibonacci
n = 0
n2 = 1

print("Sequência de Fibonacci:")
# A sequência começa em 0 e o for define até que linha da sequência será exibida
for i in range(12):
  print(f"{i}. {n}")
  n += n2
  n2 = n - n2

# Minha segunda versão da sequência de Fibonacci
def fibonacci(n):
    # Escreva o código aqui
    if n == 1:
        return 0
    elif n == 2:
        return 1
    
    return fibonacci(n-1) + fibonacci(n-2)
    
print(fibonacci(12))
