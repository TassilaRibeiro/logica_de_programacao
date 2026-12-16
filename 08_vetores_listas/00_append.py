nomes = [
    "Tassi",
    "Maria",
    "José"
    ]

idade = [
    25,
    62,
    8
    ]

n = input("Digite novo nome: ")
nomes.append(n)
id = int(input("Digite idade: "))
idade.append(id)
print("-"*40)

for i in range(len(nomes)):
    ordem = i+1
    print(f"{ordem}.\n~> Nome: {nomes[i]}\n~> Idade: {idade[i]}\n")