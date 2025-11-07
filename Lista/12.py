def maior(lista):
    if not lista:
        return None 
    maior_numero = lista[0]
    for numero in lista:
        if numero > maior_numero:
            maior_numero = numero
    return maior_numero

listTeste = [3, 5, 2, 8, 1]
print("Lista: " + str(listTeste))
print("Maior: " + str(maior(listTeste)))