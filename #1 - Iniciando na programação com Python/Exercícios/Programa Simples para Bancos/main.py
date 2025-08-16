import locale
import sys

# Configura o locale para o Brasil (formatação de moeda brasileira)
locale.setlocale(locale.LC_ALL, 'pt_BR.UTF-8')

# Definindo os usuários com suas senhas e saldo
users_data = {
    "Mateus": {"senha": "1234", "saldo": 1000},
    "Evelyn": {"senha": "123", "saldo": 1500},
    "Everthon": {"senha": "112233", "saldo": 2000},
    "Paloma": {"senha": "123456", "saldo": 3000}
}

# Função para pedir senha com tentativas limitadas
def pedir_senha():
    tentativas = 0
    while tentativas < 3:
        senha = input("Digite sua senha: ")
        if senha:  # Certificar-se de que a senha não está vazia
            return senha
        else:
            print("Senha não pode ser vazia. Tente novamente.")
            tentativas += 1
    print("Erro de segurança! O programa será encerrado.")
    sys.exit()

# Função para formatar o saldo como moeda brasileira
def formatar_saldo(saldo):
    return locale.currency(saldo, grouping=True)

# Função para realizar depósito
def realizar_deposito(username):
    senha = pedir_senha()
    if senha == users_data[username]['senha']:
        try:
            deposito = float(input("Quanto deseja depositar? R$ "))
            if deposito > 0:
                users_data[username]['saldo'] += deposito
                print(f"Depósito de {formatar_saldo(deposito)} realizado com sucesso!")
            else:
                print("Valor de depósito inválido! O valor deve ser positivo.")
        except ValueError:
            print("Erro: Por favor, insira um valor numérico válido para o depósito.")
    else:
        print("Senha incorreta! Não foi possível realizar o depósito.")

# Função para realizar saque
def realizar_saque(username):
    senha = pedir_senha()
    if senha == users_data[username]['senha']:
        try:
            saque = float(input("Quanto deseja sacar? R$ "))
            if saque > 0:
                if saque <= users_data[username]['saldo']:
                    users_data[username]['saldo'] -= saque
                    print(f"Saque de {formatar_saldo(saque)} realizado com sucesso!")
                else:
                    print("Erro: Saldo insuficiente para realizar o saque.")
            else:
                print("Erro: O valor de saque deve ser positivo.")
        except ValueError:
            print("Erro: Por favor, insira um valor numérico válido para o saque.")
    else:
        print("Senha incorreta! Não foi possível realizar o saque.")

# Função para exibir o saldo atual
def exibir_saldo(username):
    print(f"Seu saldo atual é: {formatar_saldo(users_data[username]['saldo'])}")

# Entrada de usuário
username = input("Digite seu nome de usuário: ")

# Verifica se o nome de usuário existe
if username in users_data:
    senha = pedir_senha()  # Pede a senha ao usuário
    
    # Verifica se a senha está correta
    if senha == users_data[username]["senha"]:
        print(f"Login bem-sucedido! Seu saldo é: {formatar_saldo(users_data[username]['saldo'])}")
        
        while True:
            # Opções de ação para o usuário
            print("\nO que você gostaria de fazer?")
            print("1. Depositar")
            print("2. Sacar")
            print("3. Exibir saldo")
            print("4. Sair")
            opcao = input("Escolha uma opção (1/2/3/4): ")

            if opcao == "1":
                realizar_deposito(username)  # Chama função de depósito
            elif opcao == "2":
                realizar_saque(username)  # Chama função de saque
            elif opcao == "3":
                exibir_saldo(username)  # Exibe o saldo atual
            elif opcao == "4":
                print("Saindo... Até logo!")
                break  # Encerra o loop e sai do programa
            else:
                print("Opção inválida. Tente novamente.")
    else:
        print("Senha incorreta! O programa será encerrado.")
else:
    print("Usuário não encontrado!")
