# Sistema de aprovação escolar

media = int(input("Digite a nota: "))
frequencia = int(input("Digite a frequência: "))

if frequencia < 75:
    print("Reprovado por baixa frequência.")
elif media >= 7:
    print("Aprovado.")
elif media >= 5:
    print("Recuperação.")
else:
    print("Reprovado por nota.")