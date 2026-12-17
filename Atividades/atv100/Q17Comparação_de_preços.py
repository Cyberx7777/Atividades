preco1 = float(input("Preço da embalagem 1 (R$): "))
massa1 = float(input("Massa da embalagem 1 (g): "))
preco2 = float(input("Preço da embalagem 2 (R$): "))
massa2 = float(input("Massa da embalagem 2 (g): "))

# converte gramas para quilogramas
kg1 = massa1 / 1000
kg2 = massa2 / 1000

# preço por quilograma
preco_kg1 = preco1 / kg1
preco_kg2 = preco2 / kg2

print(f"Embalagem 1: R$ {preco_kg1:.2f} por kg")
print(f"Embalagem 2: R$ {preco_kg2:.2f} por kg")