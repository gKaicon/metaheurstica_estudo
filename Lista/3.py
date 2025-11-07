alunos = []
for i in range(10):
    nome = input("Digite o nome do aluno: ")
    nota = float(input("Digite a nota do aluno: "))
    alunos.append({"nome": nome, "nota": nota})
for a in alunos:
    if(a["nota"] >= 6):
        print(f"O aluno {a["nome"]} obteve média maior igual a 6")