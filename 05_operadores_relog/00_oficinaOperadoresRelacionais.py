# Trabalham com a lógica booleana: A informação é verdadeira ou falsa

v1 = int(input("Digite valor1: "))
v2 = int(input("Digite valor2: "))
print("-"*40)
resp1 = v1 == v2 # = - igualdade
resp2 = v1 != v2 # ! - diferente
resp3 = v1 > v2 # maior que
resp4 = v1 < v2 # menor que
resp5 = v1 >= v2 # maior ou igual
resp6 = v1 <= v2 # menor ou igual

print(f"{v1} é igual a {v2}?: {resp1}")
print(f"{v1} é diferente de {v2}?: {resp2}")
print(f"{v1} é maior que {v2}?: {resp3}")
print(f"{v1} é menor que {v2}?: {resp4}")
print(f"{v1} é maior ou igual a {v2}?: {resp5}")
print(f"{v1} é menor ou igual a {v2}?: {resp6}")