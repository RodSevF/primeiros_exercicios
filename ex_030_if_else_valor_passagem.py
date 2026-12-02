import time
nome=str(input('Qual o seu nome: '))
passagem=float(input('Digite a distancia a ser percorrida em km: '))
print(f'Ola {nome}, é um prazer ter você com a gente, vou calcular o valor da sua passagem')
print('Calculando...')
time.sleep(4)
if passagem<=200:
    print(f'O valor da sua pasaagem sai por apenas R${passagem*0.5:.2f}')
else:
    print(f'Ovalor da sua passagem sai por apenas R${passagem*0.45:.2f}')
