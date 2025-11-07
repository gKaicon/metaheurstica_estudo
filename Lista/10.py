matriz = []
tam = 5
resposta = ""
ehIdentidade = True
for i in range(tam):
    linha = []
    for j in range(tam):
        while True:
            try:
                num = int(input(f"Digite o elemento [{i},{j}] da matriz: "))
                linha.append(num)
                break
            except ValueError:
                print("Entrada inv lida. Tente novamente.")
    matriz.append(linha)

print("Matriz digitada:")
for i in range(tam):
    for j in range(tam):
        if i == j:
            if matriz[i][j] != 1:
                ehIdentidade = False 
        else:
            if matriz[i][j] != 0:
                ehIdentidade =  False 
        print(f"{matriz[i][j]} \t", end="")
    print()
        
if ehIdentidade:
    resposta = "É identidade"
else:
    resposta = "Não é identidade"
print(resposta)