a = 4        # a recebe 4 (a=4, b=Não definido, c=Não definido)
b = a        # b recebe o valor atual de a (a=4, b=4, c=Não definido)
a = 9        # a recebe um novo valor (a=9, b=4, c=Não definido)
c = a + b    # c recebe a soma de a e b -> 9 + 4 (a=9, b=4, c=13)

#Os valores finais confirmados na execução são a = 9, b = 4 e c = 13.
#A instrução de atribuição b = a realiza uma cópia do valor contido na variável.
#Quando b = a é executado, o computador lê o valor atual de a (que é 4) e o armazena no espaço de memória de b.
#Portanto, quando a linha seguinte altera a para 9, essa modificação afeta apenas o espaço de memória de a, mantendo o valor 4 intacto dentro de b.
