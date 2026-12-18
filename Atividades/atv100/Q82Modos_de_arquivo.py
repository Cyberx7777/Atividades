# Modos de arquivo
# "r" = read (leitura)
# "w" = write (escrita)
# "a" = append (acrescentar)
with open("lista_dos_comportados.txt", "w", encoding="utf-8") as arquivo: 
    arquivo.write("Levi\n")
    arquivo.write("Jesse\n")
    arquivo.write("Maxwell\n")

with open("lista_dos_comportados.txt", "r", encoding="utf-8") as arquivo:
    conteudo = arquivo.read()
    print("Conteúdo gravado no arquivo:")
    print(conteudo)
