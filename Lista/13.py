def apenasPares(lista):
    if not lista:
        return None
    newLista = []
    for num in lista:
        if num % 2 == 0:
            newLista.append(num)
    return newLista

listaTeste = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
print("Lista original:")
print(listaTeste)
print("Apenas os números pares:")
print(apenasPares(listaTeste))