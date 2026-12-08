nome = input("Digite o nome do funcionário: ")
salario = float(input("Digite o salário base: "))
bonus = float(input("Digite o aumento: "))
total = salario + bonus

print("\nPROMOÇÃO DE FUNCIONÁRIO")
print("Nome: ", nome)
print("Salário base: R$", salario)
print("Bônus: R$", bonus)
print("Salário atual = R$", total)