compra = int(input('Valor da compra: '))
regiao = str(input('Região : ')).lower()

if compra <= 0:
    print('Valor da compra inválido')
elif regiao == 'local':
    if compra >= 150:
        print('Frete grátis')
    else:
        print(f'Frete de R$15, total = {compra + 15}')
elif regiao == 'outras':
    if compra >= 300:
        print('Frete grátis')
    else:
        print(f'Frete de R$30, total = {compra + 30}')
else:
    print('Região inválida')