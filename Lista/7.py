conjunto_frutas = set()
vetor_repeticoes = {}
soma = 0
while True:
    entrada = input("Digite o nome de uma fruta ou digite \"sair\" para encerrar: ")
    if entrada.lower() == "sair":
        break
    if entrada == "":
        continue
    if entrada in conjunto_frutas:
        if entrada in vetor_repeticoes:
            vetor_repeticoes[entrada] += 1
        else:           
            vetor_repeticoes[entrada] = 1
    else:
        conjunto_frutas.add(entrada)
print("Frutas repetidas e suas contagens:")

for fruta, contagem in vetor_repeticoes.items():
    soma += contagem
    print(f"{fruta}: {contagem}")    
print(conjunto_frutas)
