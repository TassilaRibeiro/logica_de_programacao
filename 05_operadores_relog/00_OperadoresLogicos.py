v1 = float(input("Valor da venda realizada: "))
v2 = float(input("Venda do mês anterior: "))

meta = 1500
resp1 = (v1>=meta) and (v2>=meta) # and: as duas informações são verdadeiras (true)
resp2 = (v1>=meta) or (v2>=meta) # or: menos uma das variáveis é verdadeira (true)
resp3 = not (v1>=meta) # not: negativa o critério aplicado
resp4 = not (v2>=meta) # not: negativa o critério aplicado
resp5 = not ((v1>=meta) or (v2>=meta)) # negativa

print(f"{v1} e {v2} são = a {meta}?: {resp1}")
print(f"{v1} ou {v2} são = a {meta}?: {resp2}")
print(f"{v1} não é {meta}?: {resp3}")
print(f"{v2} não é {meta}?: {resp4}")
print(f"{v1} ou {v2} não atingiram a meta de {meta}?: ")