populacaoA = float(input("Digite a população inicial da cidade A: "))
populacaoB = float(input("Digite a população inicial da cidade B: "))
taxaA = float(input("Digite a taxa de crescimento da população A (em %): "))
taxaB = float(input("Digite a taxa de crescimento da população B (em %): "))
anos = 0
while True:
    populacaoA *= (1.0 + (taxaA/100))
    populacaoB *= (1.0 + (taxaB/100))
    anos+=1
    if populacaoA > populacaoB:
        print(f'Serão necessários {anos} anos para que a população A ultrapasse a população B.')
        break