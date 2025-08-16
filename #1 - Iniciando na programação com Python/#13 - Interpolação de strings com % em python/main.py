"""
Interpolação básica de strings
s - string
d e i - int
f - float
x e X - Hexadecimal (ABCDEF0123456789)
"""
nome = 'Luiz'
preco = 1000.95897643
variavel = '%s, o preço é R$%.2f' % (nome, preco)
print(variavel)
print('O hexadecimal de %d é %08X' % (1500, 1500))
print(20 * '-')

try:
    nome2 = input("Digite seu nome: ")
    valor = float(input("Digite o seu salário em números: "))

    resultado = '%s, o seu salário é R$%.2f' % (nome2, valor)
    print(resultado)
    
    print(20*'-')
    
    hexadecimal = int(input("Digite o numero de conversão para hexadecimal: "))
    
    resultado2 = '%s, o valor hexadecimal de %d é %x.' % (nome2, hexadecimal, hexadecimal)
    print(resultado2)

except:
    print("Valor inválido!")