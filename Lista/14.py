def apenasInicial_A(lista):
    if not lista:
        return None
    newList = []
    for nome in lista:
        if (nome[0]) == 'a' or (nome[0]) == 'A':
            #eu poderia usar o startwith também
             newList.append(nome)
    return newList
    
listaTeste = ['ananda', 'Amanda', 'Bruno', 'Carlos', 'Ana', 'Beatriz', 'Cristina', 'Davi', 'Eduardo', 'Fernanda', 'Gabriel']
print(apenasInicial_A(listaTeste))