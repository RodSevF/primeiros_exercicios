velocidade=float(input('Qual a velocidade do carro?'))
if velocidade<=80:
    print('Velocidade permitida')
else:
    print(f'Voce ultrapassou o limite premitido que é 80km/h, em {velocidade-80} km/h, foi multado em R${(velocidade-80)*7:.2f}')