# Sistema de gerenciamento de estoque

produto = "Mouse USB"
estoque = 20

MINIMO = 5

ativo = True

print("1 - Entrada\n2 - Venda\n3 - Consultar")

opcao = input("Opção: ")

if opcao in ("1", "2"):

    quantidade = int(input("Quantidade: "))

    if quantidade <= 0:
        print("Quantidade inválida")

    elif opcao == "1":
        estoque += quantidade
        print("Entrada registrada")

    elif not ativo:
        print("Produto inativo")

    elif quantidade > estoque:
        print("Estoque insuficiente")

    else:
        estoque -= quantidade
        print("Venda registrada")

elif opcao == "3":
    print("Consulta de estoque")

else:
    print("Opção inválida")

print(f"{produto}: {estoque} unidades")

if estoque <= MINIMO:
    print("Alerta de reposição")