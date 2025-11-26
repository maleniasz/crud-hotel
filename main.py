from conexao_banco.config_db import criar_conexao
from user.users import inserir_usuario, login
from reserva.reservas_quarto import reservas, DeletarReserva
from reserva.reservas_quarto import ver_reserva
import getpass
import os

con = criar_conexao()

while True:
    print("--------BEM VINDO AO HOTEL---------")
    print("1 - fazer login \n2 - se cadastrar\n3 - sair  ")
    opcao = int(input("Escolha uma das opções acima: "))
    if opcao not in [1, 2, 3]:
        print("Opção inválida")
        continue
    if opcao == 1:
        email = input("Digite seu email: ")

        # validação do email
        if "@" not in email:
            print("Email inválido! O email deve conter '@'.")
            continue
        elif ".com" not in email:
            print("Email inválido! O email deve conter .com.")
            continue

        senha = getpass.getpass("Digite sua senha: ")
        usuario_logado = login(email, senha)
        os.system('cls')

        if usuario_logado:
            id_hospede = usuario_logado[0]
            print(f"BEM VINDO {usuario_logado[1]}")

            print("O que você procura?")
            print("1 - Fazer reserva \n2 - Cancelar reserva ")
            opcao = int(input("Escolha uma das opções acima: "))

            if opcao == 1:
                os.system('cls')
                print(f"RESERVA PARA: {usuario_logado[1]}")
                reservas(opcao, id_hospede)
            if opcao == 2:
                os.system('cls')
                print(f"RESERVA PARA: {usuario_logado[1]}")
                DeletarReserva(id_hospede)

        else:
            print("USUÁRIO OU SENHA INVÁLIDOS")
            continue
#cadastro
   
    elif opcao == 2:
        email = input("Digite seu email: ")

        if "@" not in email:
            print("Email inválido! O email deve conter '@'.")
            continue
        elif ".com" not in email:
            print("Email inválido! O email deve conter .com.")
            continue
        senha = getpass.getpass("Digite sua senha: ")
        cpf = int(input("Digite seu CPF: "))

        inserir_usuario(email, senha, cpf)
        print("CADASTRO REALIZADO!")
        break

#sair 
    elif opcao == 3:
        print("\nSaindo...\n") 
    break

   