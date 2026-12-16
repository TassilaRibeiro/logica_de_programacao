# Lista: Aplicação de vários dados diferentes em uma única variável
nome = [
    "Tassi", # posição 0
    "João", # posição 1
    "Maria" # posição 2
    ]
idade = [
    25,
    12,
    37
    ]
profissao = [
    "Arquivista",
    "Estudante",
    "Instrutora"
    ]

# print(f"Nomes: {nome}\nIdades: {idade}\nProfissões: {profissao}")
# print[variavel]

linha = "-"*40
t = len(nome) # Len: Medir o tamanho da lista
while True:
        posicao = int(input("Digite um número: "))
        print(f"{linha}\n")
        print(f"Tamanho da lista: {t} posições")
        if posicao < t or posicao > -t:
            print(f"Nome: {nome[posicao]}")
            print(f"Idade: {idade[posicao]}")
            print(f"Profissão: {profissao[posicao]}")
            print(f"{linha}\n")
        else:
            print(f"Posição {posicao} é inválida.")