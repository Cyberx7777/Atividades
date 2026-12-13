material = float(input("Digite o valor do material: "))
quantidade = int(input("Digite a quantidade de material: "))
pago = float(input("Digite o valor que foi pago: "))

mult = material * quantidade
troco = pago - mult

print(f"O valor total do material e: {mult:.2f}")
print(f"O valor do troco e: {troco:.2f}")

