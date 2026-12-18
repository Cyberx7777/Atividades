'''
O if Serve para criar uma condição, o elif é usando para
uma segunda condição, e o else e caso nenhuma das condições
for verdadeira
'''
n = int(input('Escolha um número inteiro: '))
if n % 2 == 0:
    print('Número par')
elif n % 2 == 1:
    print('Impar')
else:
    print('Zero')