# Lista de convidados

nomes = []
n = input("Digite o nome do convidado: ")
nomes.append(n)

print("-"*40)

while True:
    for i in range(len(nomes)):
        ordem = i+1
        print(f"{ordem}.\n~> Nome: {nomes[i]}")