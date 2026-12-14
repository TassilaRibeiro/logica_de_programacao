print("#"*40)
print("~ MENU DE OPÇÕES ~")
print("1. Para somar\n2. Para subtrair\n3. Para multiplicar\n4. Para dividir")
print("0. Para sair")
print("#"*40)

v1 = float(input("valor1: "))
v2 = float(input("valor2: "))
opcao = int(input("Digite uma opção: "))

if opcao == 1:
    print(f"A soma de {v1} + {v2} = {v1+v2}")
elif opcao == 2:
    print(f"A subtração de {v1} - {v2} = {v1-v2}")
elif opcao == 3:
    print(f"A multiplicação de {v1} * {v2} = {v1*v2}")
elif opcao == 4:
    print(f"A divisão de {v1} / {v2} = {v1/v2}")

print("~ OPERAÇÃO ENCERRADA ~")