# SISTEMA DE COBRANÇA DE ESTACIONAMENTO
# Desenvolver um programa para calcular cobrança

VALOR_HORA = 8
TAXA_FIXA = 5
HORAS_UTILIZADAS = 4

resultado = VALOR_HORA * HORAS_UTILIZADAS
cobranca = TAXA_FIXA
total = resultado + cobranca
horas = float(input("Horas utilizadas: "))

print("~ ESTACIONAMENTO ~")
print("-"*40)
print(f"Valor das horas: R$ {resultado:.2f}")
print(f"Taxa fixa: R$ {cobranca:.2f}")
print(f"Total a pagar: R$ {total:.2f}")