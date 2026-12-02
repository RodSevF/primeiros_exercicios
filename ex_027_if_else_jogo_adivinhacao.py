import random
from time import sleep
print('--=--=--=--=--=--=--=--=--=--=--=')
print('BEM VINDO AO JOGO DE ADIVINHAÇÃO')
print('--=--=--=--=--=--=--=--=--=--=--=')
print('Adivinhe o numero entre 0 e 5 que eu vou jogar!')
n=int(input('Digite um numero entre 0 e 5: '))
print(f'Você escolheu o numero {n}')
print('Processando...')
sleep(2)
n2=random.randint(0,5)
sleep(3)
n2=random.randint(1,5)
print(f'Eu jogo {n2}')
if n==n2:
    print('Parabens! você ganhou')
else:
    print('Hahaha, você perdeu!')