# Sistema de controle de acesso

usuario = input("Digite o nome de usuário: ").strip().lower()
senha = input("Digite sua senha: ")
ativo = input("Ativo (s/n): ").strip().lower()

if usuario == "admin" and senha == "1234":

    if ativo == "s":
        print("Acesso autorizado.")
    else:
        print("Acesso bloqueado.")

else:
    print("Credenciais inválidas.")