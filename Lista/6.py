pessoas = []
for i in range(5):
    nome = input("Digite o nome: ")
    idade = int(input("Digite a idade: "))
    pessoas.append((nome, idade))
for p in pessoas:
    print(f"O(a) {p[0]} tem {p[1]} anos de idade.")
print("--- Pessoas com 18 anos ou mais ---")
for p in pessoas:
    if(p[1] >= 18):
        print(f"O(a) {p[0]} tem 18 anos ou mais.")