pecas = int(input("Informe a quantidade de peças: "))
capacidade = int(input("informe a capacidede da caixa: "))

caixas_compl = pecas // capacidade
pecas_sobrando =  pecas % capacidade 

if pecas_sobrando > 0:
    total = caixas_compl + 1
else:
    total = caixas_compl

print("Total de caixas necessárias: ", total)
print("Pecas sobrando: ", pecas_sobrando)  
print("Caixas completas: ", caixas_compl)