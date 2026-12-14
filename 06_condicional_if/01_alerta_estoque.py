# Alerta de estoque mínimo

quantidade = int(input("Quantidade de produtos: "))
MINIMO = 5

if quantidade <= MINIMO:
    print("Alerta! Estoque vazio!")
print("Verificação concluída.")