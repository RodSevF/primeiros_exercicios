diaria=float(input('Quantos dias alugados? '))
km=float(input('Quantos km rodados? '))
valor=diaria*60+km*0.15
print('O valor total do aluguel:{:.2f}'.format(valor))