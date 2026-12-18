while True:
    entrada = input("Digite um número inteiro: ")
    try:
        numero = int(entrada)
        break
    except ValueError:
        print("Erro: entrada inválida. Por favor, digite apenas números inteiros.")

print(f"Número inteiro aceito: {numero}")

#ValueError é mais especifico,trata so o erro de conversão esperado.