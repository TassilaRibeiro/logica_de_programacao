linhas = "#"*40
cabecalho = linhas + "\nCONTROLE DE ESTOQUE\n" + linhas
produto = "\nComputador fictício i7 18gb RAM, SSD 500gb\n"
valor = 1850.90
quantidade = 3

exibir = cabecalho + produto
valortotal = valor * quantidade

print(exibir)
print(f"Valor: R$ {valor:.2f}")
print(f"Quantidade: {quantidade}")
print(f"Valor total = R$ {valortotal:.2f}")