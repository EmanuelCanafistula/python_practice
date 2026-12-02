def handle_shopping_cart(orders):
    # Crie um dicionário vazio para o carrinho de compras
    cart = {}
    quantidade = 0
    chave = ""

    # Processe cada pedido na lista
    for order in orders:
        try:
            # Divida o pedido, verifique o formato e a quantidade, depois adicione-o ao carrinho
            quantidade = "".join(q for q in order if q in "-0123456789")
            chave = "".join(c for c in order if c not in ":-0123456789")
            
            if ":" not in order:
                print(f"Invalid format: {order}")
            elif int(quantidade) < 0:
                print(f"Negative quantity not allowed: {order}")
            elif chave in cart:
                cart[chave] += int(quantidade)
            else:
                cart[chave] = int(quantidade)
                

        
        except ValueError:
            # A quantidade não era um número
            print(f"Invalid quantity: {order}")

        except Exception as e:
            # Qualquer coisa inesperada
            print(f"Unexpected error: {e}")

    # Retorne o carrinho completo
    return cart

print(handle_shopping_cart(["grapes:4","peas:-1","carrots","fish:2"]))
