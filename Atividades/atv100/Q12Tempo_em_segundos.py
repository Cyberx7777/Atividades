s = 15201456

horas = s // 3600
minutos = (s % 3600) // 60
segundos = s % 60

print(f"{horas} horas, {minutos} minutos e {segundos} segundos")