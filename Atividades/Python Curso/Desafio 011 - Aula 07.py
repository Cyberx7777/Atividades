Largura = int(input('Digite a largura da parede: '))
Altura = int(input('Digite a altura da parede: '))

Area = Largura * Altura
Tinta = Area / 2

print(f'Para pintar uma parede de {Largura}x{Altura} voce preenche uma {Area}m² e precisará de {Tinta}l de tinta.')