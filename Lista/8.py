alunos = []
media = 0
alunoMaiorNota = {"nome": "", "nota": -1.0}
maiorNota = -1

while True:
    entrada = input("Digite o nome de um aluno ou digite \"sair\" para encerrar: ")
    if entrada.lower() == "sair":
        break
    if entrada == "":
        continue
    else:
        entradaNota = float(input(f"Digite a nota de {entrada}: "))
        alunos.append({"nome": entrada, "nota": entradaNota})
        media += entradaNota
        if entradaNota > alunoMaiorNota["nota"]:
            alunoMaiorNota = {"nome": entrada, "nota": entradaNota}
            maiorNota = entradaNota
media /= len(alunos)

print(f"\nMédia da turma: {media:.2f}")
print(f"Aluno com a maior nota: {alunoMaiorNota['nome']} ({alunoMaiorNota['nota']})")
print("Alunos acima da média:")
for a in alunos:
    if a["nota"] > media:
        print(f"{a["nome"]};", end="")
