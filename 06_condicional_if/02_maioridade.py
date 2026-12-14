# Verificação de maioridade
idade = int(input("Digite sua idade: "))

if idade < 0:
    print("Idade inválida.")
elif idade >= 18:
    print("Idade válida.")
else:
    print("Menor de idade.")