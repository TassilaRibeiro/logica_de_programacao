# INPUT: Receber dados digitados diretamente no teclado
# Por padrão, TODO INPUT É UMA STRING
# nome = input("Digite seu nome:")
# print(f"Seja bem vindo, {nome}!")

# CONVERTENDO INPUT
# int(input(". . ."))
# float(input(". . ."))

valor1 = float(input("Digite o valor do produto: "))
quantidade = int(input("Digite a quantidade: "))
total = valor1 * quantidade
print(f"Total = R$ {total:.2f}")