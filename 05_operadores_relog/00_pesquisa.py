frase = "Era uma vez uma rã ranzinza"
pesquisa = input("Digite uma pesquisa: ")
resp1 = frase.find(pesquisa) # Retorna a posição
resp2 = pesquisa in frase # Retorna true ou false

print(f"Frase {frase}")
print(f"Encontrou ({pesquisa}) na frase?: {resp1}")
print(f"Encontrou ({pesquisa}) na frase?: {resp2}")