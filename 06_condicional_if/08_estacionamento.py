# Sistema de estacionamento

horas = int(input("Horas inteiras: "))

if horas <= 0:
    print("Tempo inválido")

else:

    if horas == 1:
        total = 8

    elif horas <= 4:
        total = 8 + (horas - 1) * 5

    else:
        total = 30

    print(f"Total: R$ {total:.2f}")