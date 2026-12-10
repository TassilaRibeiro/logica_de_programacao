# Controle de distribuição de logística

quantidade = int(input("Quantidade de produtos: "))
capacidade = 24

caixas = quantidade // capacidade
sobras = quantidade % capacidade

print("Caixas completas:",caixas)
print("Produtos restantes:",sobras)