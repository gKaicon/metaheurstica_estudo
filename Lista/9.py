matriz = []
tam = 5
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
        print(f"{matriz[i][j]} \t", end="")
    print()