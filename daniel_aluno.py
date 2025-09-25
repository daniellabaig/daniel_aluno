nome_correto = "Daniel"  # Nome predefinido
tentativas = 0
max_tentativas = 3  # Limite de tentativas

while tentativas < max_tentativas:
    nome_digitado = input("Digite o nome do aluno: ")
    tentativas += 1
    
    if nome_digitado.lower() == nome_correto.lower():
        print("O nome digitado está correto!")
        break
    else:
        print(f"O nome digitado ({nome_digitado}) não corresponde ao nome esperado ({nome_correto}).")
        if tentativas < max_tentativas:
            print(f"Tente novamente. Você tem {max_tentativas - tentativas} tentativa(s) restante(s).")
        else:
            print("Número máximo de tentativas atingido.")