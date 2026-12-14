# Sistema de desconto comercial

total = float(input("Digite o valor da compra: R$ "))

if total < 0:
    print("Valor inválido.")
else:
    if total >= 500:
        taxa = 15

    elif total >= 200:
        taxa = 10

    elif total < 200:
        taxa = 5

desconto = total * taxa / 100

print(f"Desconto: {taxa}%")
print(f"Total: R$ {total - desconto:.2f}")