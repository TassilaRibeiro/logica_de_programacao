# Criar uma lista com quatro dados sobre: Produto, preço e estoque

produto = [
    "Lápis",
    "Borracha",
    "Caderno",
    "Livro"
    ]

preco = [
    2,
    4,
    15,
    20
    ]

estoque = [
    20,
    40,
    5,
    5
    ]

t = len(produto)
valor = preco
while True:
    posicao = int(input("Digite o número correspondente ao produto: "))
    total = valor[posicao] * estoque[posicao]
    print("-"*50)
    print(f"Lista de produtos: {t}")
    if posicao < t or posicao > -t:
        
        print(f"Produto: {produto[posicao]}.")
        print(f"Preço: R$ {preco[posicao]:.2f}".replace(".",","))
        print(f"Estoque: {estoque[posicao]} disponíveis.")
        print(f"Valor total do estoque = R$ {total:.2f}".replace(".",","))
        print("-"*50)
        print("\n")
    else:
        (f"Opção {posicao} inválida.")