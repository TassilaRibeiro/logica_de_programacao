# Listar dois produtos, preços e estoques

produto = [
    "Atari 2600",
    "Cartucho Pong",
    "Controle Atari"
    ]

preco = [
    500,
    30,
    25
    ]

estoque = [
    5,
    20,
    12
    ]

t = len(produto)
valor = preco
prod = input("Digite o nome do produto: ")
prc = float(input("Digite o valor: "))
est = int(input("Digite a quantidade: "))

produto.append(prod)
preco.append(prc)
estoque.append(est)

print("#"*50)

print(f"Lista de produtos: {t}")
for i in range(len(produto)):
    ordem = i+1
    if ordem < t or ordem > -t:
        
        print(f"{ordem}.Produto: {produto[i]}.")
        print(f"Preço: R$ {preco[i]:.2f}".replace(".",","))
        print(f"Estoque: {estoque[i]} disponíveis.")
        total = preco[i] * estoque[i]
        print(f"Valor total do estoque = R$ {total:.2f}".replace(".",","))
        print("-"*50)

    else:
        (f"Opção {ordem} inválida.")