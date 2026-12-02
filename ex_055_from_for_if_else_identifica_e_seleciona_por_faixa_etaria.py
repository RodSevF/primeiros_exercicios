from datetime import date
totalmaior=0
totalmenor=0
for a in range (1, 8):
    ano=int(input(f'{a}º - Digite o ano de nascimento: '))
    data_atual=date.today().year
    idade=data_atual-ano
    if idade>=21:
        totalmaior+=1
    else:
        totalmenor+=1
print(f'O total de pessoas maiores é {totalmaior}')
print(f'O toral de pessoas menores é {totalmenor}')