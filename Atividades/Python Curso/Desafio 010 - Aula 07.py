Balance = float(input("Digite o valor do seu saldo: R$ "))

Dolar = Balance / 5.07 # 16/10/26
Iene = Balance / 0.031 # 16/10/26
Peso = Balance / 0.298 # 16/10/26
Libra = Balance / 6.75 # 16/10/26

print(f"Com R$ {Balance:.2f} voce pode converter para: \nDolar: $ {Dolar:.2f} \nIene ¥ {Iene:.2f} \nPeso: $ {Peso:.2f} \nLibra: £ {Libra:.2f}")