#Aqui eu farei o meu primeiro comentário, meu primeiro script em python. Uma
#linha de código que escreve "Hello World" na tela do usuário.
print("Hello World!")

Nome = input("Digite seu nome: ") # String
Idade = int(input("Digite a sua idade: ")) # Int
Salário = float(input("Digite o seu salário: ")) # Float
eFuncionario = True # Boolean

print(f"Seu nome é {Nome}")
print(f"Sua idade é {Idade}")
print(f"Seu salário é: {Salário}")

if eFuncionario == True:
    print("Você é funcionário.")
else:
    print("Você não é funcionário.")
