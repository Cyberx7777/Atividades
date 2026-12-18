def dobro(numero):
    numero = numero * 2
    return numero #o return vai guardar as informacoes e despejar para a variavel que chamou a funcao.
    
numero = int(input('Qual número você quer ver o dobro: '))
n = dobro(numero) #o return despejou as informacoes para a variavel n.
print(n) #vai ser exibido no terminal.