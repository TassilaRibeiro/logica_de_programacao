# Calculadora com menu de operações

print("1 - Somar\n2 - Subtrair\n3 - Multiplicar\n4 - Dividir")

opcao = input("Opção: ")

if opcao in ("1", "2", "3", "4"):

    a = float(input("Primeiro número: "))
    b = float(input("Segundo número: "))

    if opcao == "1":
        print("Resultado:", a + b)

    elif opcao == "2":
        print("Resultado:", a - b)

    elif opcao == "3":
        print("Resultado:", a * b)

    elif b != 0:
        print("Resultado:", a / b)

    else:
        print("Divisão por zero não permitida")

else:
    print("Opção inválida")