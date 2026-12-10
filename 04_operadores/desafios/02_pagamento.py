# Simulação de pagamento à vista e parcelado

tx_desconto = 10 #desconto para pagamento à vista
tx_parcela = 6 #taxa de 6% parcelado

valor_compra = float(input("Valor da compra: "))
parcelas = int(input("Número de parcelas: "))
print("\n")
valor_desconto = valor_compra * tx_desconto / 100
valorcom_desconto = valor_compra - valor_desconto

valorda_taxa = valor_compra * tx_parcela / 100
valorcom_taxa = valor_compra + valorda_taxa

valor_parcela = valorcom_taxa / parcelas

print(f"Valor da compra: R$ {valor_compra:.2f}".replace(".",","))
print(f"Quantidade de parcelas: {parcelas}")
print("-"*40)
print("~ SIMULAÇÃO À VISTA ~")
print(f"Valor com desconto: R$ {valorcom_desconto:.2f}".replace(".",","))
print("-"*40)
print("~ SIMULAÇÃO DAS PARCELAS ~")
print(f"Valor da parcela: R$ {valor_parcela:.2f}".replace(".",","))
print(f"Valor com taxa: 8x de R$ {valorcom_taxa:.2f}".replace(".",","))
print("-"*40)