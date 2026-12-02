import random
numero_sorteado=random.randint(1, 10)
contador=0
print('-=-'*15)
print('------BEM VINDO AO JOGO DA ADIVINHAÇÃO------')
print('-=-'*15)
print('<<<<<<<<<<<<<Faça a sua aposta>>>>>>>>>>>>>>>')
while True:
    numero=int(input('Digite um numero de 1 a 10: '))
    contador+=1
    if numero==numero_sorteado:
        break
    elif numero<numero_sorteado:
        print('Mais... Tente novamente')
    else:
        print('Menos... Tente novamente!')
if contador<=1:
    print('Em apenas uma tentativa você me ganhou, isso não é possivel, deve ter roubado!')
elif contador<=4:
    print(f'Nada mal, conseguiu me ganhar com apenas {contador} tentativas, parabéns! ')
elif contador<=6:
    print(f'Com {contador} tentativas até da para dizer que me ganhou.')
else:
    print(f'Você acertou com {contador} tentativas, mas perdeu, para ganhar tem que ser com até 6 tentativas.')
