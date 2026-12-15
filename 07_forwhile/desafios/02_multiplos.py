# Gerador de múltiplos

n = int(input("Número: "))

if n <= 0:
    print(f"Número inválido.")

for i in range(1, 6):
    print(f"{n * i}")