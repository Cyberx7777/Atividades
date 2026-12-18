aluno = {
    "nome": "rafael",
    "idade": 15,
    "curso": "IA"
}
email = aluno.get("email", "Não informado")
print(email)
#com cochetes daria erro, com o get voltaria um valor