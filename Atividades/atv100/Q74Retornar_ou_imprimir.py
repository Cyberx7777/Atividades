def versão_a(a,b):
    print(a+b)
def versão_b(a,b):
    return a + b
    
a = int(input('Digite um número: '))
b = int(input('Digite outro número: '))
versão_a(a,b)
resultado = versão_b(a,b)
mult_a = versão_a(a,b) * 3
mult_b = resultado * 3
print(mult_a)
print(mult_b)

'''
Usar a versão A vai ocasionar na falta
de retorno de valor, ou seja, quando ela
recebe os valores, ela sempre retorna NONE.
Logo, quando vamos fazer a operação, o py entende
como NONE * 3, Por isso da erro
'''