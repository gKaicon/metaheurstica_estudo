populacaoA = 80000
populacaoB = 200000
anos = 0
while True:
    populacaoA *= 1.03
    populacaoB *= 1.015
    anos+=1
    if populacaoA > populacaoB:
        print(f'Serão necessários {anos} anos para que a população A ultrapasse a população B.')
        break