frase = "Wow! Did Hannah see that Race car? Mom was there too. Hannah did see it!"

def analyze_text(text):
    # Sua solução aqui
    palavras = []

    # 1. Divida o texto em palavras e normalize-as
    # (torne minúsculas e remova a pontuação)
    palavras = text.lower().split(" ")
    palavras = sorted([palavra.strip('.,!?;:"()') for palavra in palavras])
    
    # 2. Conte as ocorrências de cada palavra
    contador = [palavras.count(palavra) for palavra in palavras]

    # 3. Encontre o número de palavras únicas
    palavras_unicas = sum([id for id in contador if id == 1])
    
    # 4. Identifique palavras repetidas (que aparecem mais de uma vez)
    palavras_duplicadas = sorted(list(set([palavra for i, palavra in enumerate(palavras) if contador[i] > 1])))
    contador = sum([palavras_duplicadas.count(palavra) for palavra in palavras_duplicadas])
    palavras_unicas += contador
    # 5. Encontre palavras palíndromas
    palindromos = sorted(list(set([palavra for palavra in palavras if palavra == palavra[::-1]])))
    
    # 6. Retorne os resultados em um dicionário com listas ordenadas
    dicionario = {
        'unique_count': palavras_unicas,
        'repeated_words': palavras_duplicadas,
        'palindromes': palindromos
    }

    return dicionario

print(analyze_text(frase))
