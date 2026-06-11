nome = str(input("Digite seu nome: "))
saldo = float(input("Digite seu saldo: "))

while saldo > 0:

    print("Olá," , nome, "qual valor você deseja sacar? ")
    saque = float(input("Digite o valor do saque: "))

    if saque == 0:
        print("Atendimento encerrado")
        break

    elif saque < 0:
        print("Valor inválido")

    elif saque > saldo:
        print("Saldo insuficiente")

    else:
        saldo -= saque
        print(f"Você realizou um saque de: R${saque:.2f} Seu saldo atual é: R${saldo:.2f}.")
        print("Saque realizado com sucesso!")
        