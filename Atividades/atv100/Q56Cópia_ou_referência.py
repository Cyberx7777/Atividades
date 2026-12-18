a = [1, 2]
b = a
b.append(3)
print(a)

a = [1, 2]
b = a.copy()
b.append(3)
print(a)

# no experimento A, juntamos A e B ai o py nao cria uma lista nova
# no experimento B, pegamos o A e copiamos para o B