# Contagem de números pares

contador = 0
for n in range(1,7):
    if n == 1:
        continue
    contador+=1
    print(f"{contador}. Contador {n}")

if n % 2 == 0:
    print("Par.")
else:
    print("Ímpar.")