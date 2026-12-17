# Pesquisa de preços

precos = []

for i in range(5):

    precos = float(input(f"Vendas {i+1}: "))

    while i < len(precos):
        i += 1

        precos = float(input("Venda: "))

    precos.append(precos)

print(f"Média: {sum(precos)/len(precos):.2f}")

print("Maior:", max(precos))
print("Menor:", min(precos))
print(f"Venda {i+1}: R$ {precos[i]:.2f}")
print(f"Total: R$ {sum(precos):.2f}")