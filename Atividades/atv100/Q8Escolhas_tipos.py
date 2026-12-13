#Um colega escolheu float para guardar quatro dados: CEP, quantidade de alunos, preço de um produto e resposta sim/não.

#A variavel CEP deve ser do tipo str, pois o CEP é um código que não será usado para cálculos matemáticos, e sim para identificação de endereços.
#A variavel Alunos deve ser do tipo int, pois é um valor discreto.
#A variavel Produto deve ser do tipo float, pois é um valor contínuo.
#A variavel resposta sim/não deve ser do tipo bool, pois é um valor lógico.

#Exemplo

CEP = "60165-040"
Alunos = 30
Produto = 19.99
resposta_sim_nao = True

print(f"CEP: {CEP}, Alunos: {Alunos}, Produto: {Produto}")
print(f"Resposta (Sim/Não): {'Sim' if resposta_sim_nao else 'Não'}")