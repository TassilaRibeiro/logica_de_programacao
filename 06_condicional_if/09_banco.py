# Sistema bancário de depósitos e saques

saldo = 500.0

print("1 - Depositar\n2 - Sacar\n3 - Consultar")

opcao = input("Opção: ")

if opcao == "1" or opcao == "2":

    valor = float(input("Valor: "))

    if valor <= 0:
        print("Valor inválido")

    elif opcao == "1":
        saldo += valor
        print("Depósito realizado")

    elif valor <= saldo:
        saldo -= valor
        print("Saque realizado")

    else:
        print("Saldo insuficiente")

elif opcao == "3":
    print("Consulta de saldo")

else:
    print("Opção inválida")

print(f"Saldo: R$ {saldo:.2f}")