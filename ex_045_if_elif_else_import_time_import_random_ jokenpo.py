import time
import random
print('>>'*20)
print('Jokenpô'.center(40))
print('<<'*20)
print('-----Vejamos se é capaz de me ganhar----'.center(40))
print(' Pedra-----Papel-----Tesoura'.center(40))
nome=input('Faça a sua escolha: ').strip().capitalize()
print('Pensando...')
time.sleep(3)
lista=['Pedra', 'Papel', 'Tesoura']
sorteado=random.choice(lista)
print(f'Eu vou de {sorteado}')
if nome == sorteado:
    print('Empate jogue novamente')
elif nome=='Pedra' and sorteado=='Tesoura':
    print('Parabéns você ganhou!')
elif nome=='Pedra' and sorteado=='Papel':
    print('Vacê perdeu!')
elif nome=='Papel' and sorteado=='Pedra':
    print('Parabéns você ganhou!')
elif nome=='Papel' and sorteado=='Tesoura':
    print('Você perdeu!')
elif nome=='Tesoura' and sorteado=='Papel':
    print('Parabéns você ganhou')
elif nome=='Tesoura' and sorteado=='Pedra':
    print('Você perdeu')
else:
    print('Palavra invalida, tente novamente.')