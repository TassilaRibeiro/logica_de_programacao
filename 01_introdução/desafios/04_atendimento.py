# SISTEMA DE ATENDIMENTO: Utilizar comentários e comandos de saída

print("CENTRAL DE ATENDIMENTO")
# Mensagem inicial
print("-"*50)
print("Olá! Bem-vindo ao espaço virtual de suporte ao cliente. Para iniciarmos, por favor, informe o seu nome completo e o CPF.")
# Após a informação, aparecerá as instruções para serem selecionadas
print("-"*50)
print("Certo! Agora, digite o número correspondente ao que procura.")
# O usuário receberá opções referentes aos serviços que são ofertados virtualmente e só poderá escolher uma opção por vez
print("|1. Consultar a disponibilidade de um livro")
print("|2. Verificar o andamento do seu pedido")
print("|3. Cadastrar um novo cartão")
print("|4. Cancelar a assinatura do clube")
print("|5. Outros")
# Após a seleção da opção, aparecerá uma nova instrução
print("-"*50)
print("Você selecionou a opção 1. Qual o livro que deseja? Por favor, informe o nome do título e do autor.")
# Após a descrição do título do livro e do autor, a máquina virtual irá verificar a disponibilidade, juntamente de duas informações adicionais: O idioma e o valor
print("-"*50)
print("-> LIVRO: Menina bonita do laço de fita")
print("-> AUTOR(A): Ana Maria Machado")
print("-> IDIOMA: Português - BRA")
print("-> VALOR: R$ 15,00\n")
print(" Gostaria de reservá-lo para compra?")
print("1. Sim")
print("2. Não")
# Se o cliente escolher sim, será redirecionado para uma página de pagamento online. Se o cliente escolher não, ele retornará para a tabela de opções
print("-"*50)
print("Ótimo, seu livro está reservado! Entre no link abaixo para confirmar o pagamento e gerar o seu comprovante. Caso queira continuar o atendimento, digite _quero prosseguir_. Se deseja encerrar o atendimento, digite _quero encerrar_")
# O cliente encerrou o atendimento
print("-"*50)
print("Agradecemos a preferência, tenha uma ótima leitura! :D")