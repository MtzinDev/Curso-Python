a = 'A'
b = 'B'
c = 1.1

string = 'a={} b={} c={:.2f}' #string = 'a={0} b={1} c={2:.2f}' 
formato = string.format(a, b, c)

print(formato)
print('"Já sei"')

nome = "Luiz"
idade = 23
formato = '{n} tem {i} anos'
print(formato.format(n=nome, i=idade))