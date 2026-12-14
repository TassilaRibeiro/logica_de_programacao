string = "ribeirotassi.gd@gmail.com"
contar = len(string) # len: contar caracteres
posicao = string[0] # Toda posição inicial é zero (0)
posicaofim = string[-1] # Pegar o último dado
partestring = string[0:3] # Primeira a terceira posição
maiuscula = string.upper() # Transforma tudo em maiúsculo
minuscula = string.lower() # Transforma tudo em minúsculo
busca = input("Pesquisar na string por: ")
resultado = busca in string # Torna verdadeiro se a busca existir dentro da string

print(f"A palavra {string} possui {contar} letras.")
print(f"A letra inicial: {posicao}")
print(f"A última letra: {posicaofim}")
print(f"As três primeiras letras: {partestring}")
print(f"A busca por {busca} na string é: {resultado}")