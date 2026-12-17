# Lista de compras

produtos = [
    "Arroz",
    "Feijão",
    "Leite"
    ]

produtos.append("Leite")

produtos[0] = "Arroz"

produtos.remove("Leite")

removido = produtos.pop()

print("Removido:", removido)
print(produtos)