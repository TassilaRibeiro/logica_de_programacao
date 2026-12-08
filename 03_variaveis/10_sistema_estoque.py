produto = input("Digite o nome do produto: ")
estoque_inicial = int(input("Digite a quantidade inicial: "))
entrada = int(input("Digite a quantidade recebida: "))
saida = int(input("Digite a quantidade vendida: "))
estoque_final = estoque_inicial + entrada - saida

print("\nSISTEMA DE CONTROLE DE ESTOQUE")
print("Produto: ",produto)
print("Estoque inicial: ",estoque_inicial)
print("Entrada: ",entrada)
print("Saída: ",saida)
print("Estoque final: ",estoque_final)