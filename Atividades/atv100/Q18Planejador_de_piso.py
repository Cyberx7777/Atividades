comprimento = float(input("Comprimento da sala em metros: "))
largura = float(input("Largura da sala em metros: "))
lado = float(input("Lado da placa em metros: "))

area_sala = comprimento * largura
area_placa = lado * lado


qtd = area_sala / area_placa
qtd_minima = int(qtd)
if qtd_minima < qtd:
    qtd_minima += 1


qtd_reserva = qtd_minima * 1.10
qtd_com_reserva = int(qtd_reserva)
if qtd_com_reserva < qtd_reserva:
    qtd_com_reserva += 1

print(f"Área da sala: {area_sala:.2f} m²")
print(f"Quantidade mínima: {qtd_minima} placas")
print(f"Quantidade com reserva 10%: {qtd_com_reserva} placas")