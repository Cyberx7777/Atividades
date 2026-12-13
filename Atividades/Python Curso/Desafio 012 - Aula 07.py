Produto = int(input("Digite o valor do produto: R$ "))
Desconto = Produto * 0.05
Final = Produto - Desconto

print(f'O valor do produto é R$ {Produto:.2f} e com o desconto aplicado de 5% o valor final fica de R$ {Final:.2f}')