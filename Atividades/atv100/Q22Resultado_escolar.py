n1 = int(input('Nota 1: '))
n2 = int(input('Nota 2: '))

media = (n1 + n2) / 2

if media >= 7:
    print('aprovado')
elif media > 4 and media < 7:
    print('recuperação')
else:
    print('reprovado')