import re
especiais = ["+", "-", "*", "/", "%", "_", "#", "@", "$", "!", "&", "(", ")", "=", "§", "|", ".", ">", "<", "^"]

while True:
    senha = input("Digite sua senha: ")

    if len(senha) >= 8:
        print("Sua senha contém mais de 8 caracteres!")
    else:
        print("Senha curta, sua senha precisa ter pelo menos 8 caracteres")
        

    if senha != senha.lower():
        print("Sua senha contém uma letra maiúscula!")
    else:
        print("Sua senha precisa conter pelo menos um caractere maiúsculo")


    if re.search(r"[+\-*/%_#@$!&()=§|.><^]", senha):
        print("Sua senha contém caractere especial!")
    else:
        print(f"Sua senha precisa conter pelo menos um caractere especial: {especiais}")


    if re.search("[0123456789]", senha):
        print("Sua senha contém número!")
    else:
        print("Sua senha precisa conter pelo menos um numero")