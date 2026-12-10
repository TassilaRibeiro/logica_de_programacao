# Utilizar os operadores // e %
quantidade = int(input("Quantidade de produtos: "))
capacidade = 12

caixas = quantidade // capacidade
sobras = quantidade % capacidade

print("Caixas completas:",caixas)
print("Produtos restantes:",sobras)