import random
import time
print('>>>>>>>>Jokenpô<<<<<<<<')
contador_jogador=0
contador_comp=0
contador_emp=0
lista=['pedra', 'papel', 'tesoura']
while True:
    print('-=-'*20)
    print('-Pedra- -Papel- -Tesoura-')
    jogada=input('Faça a sua jogada: ').strip().lower()
    if jogada not in ['pedra', 'papel', 'tesoura']:
        print('Jogada inválida, tente novamente.')
        continue
    sorteado=random.choice(lista)
    print(f'Eu vou de {sorteado}')
    print('Processando resultado...')
    time.sleep(2)
    if jogada==sorteado:
        contador_emp+=1
        print('Empate, vamos de novo!')
    elif jogada=='pedra' and sorteado=='tesoura':
        contador_jogador+=1
        print('Parabéns você ganhou!')
    elif jogada=='tesoura' and sorteado=='papel':
        contador_jogador+=1
        print('Parabéns você ganhou!')
    elif jogada=='papel' and sorteado=='pedra':
        contador_jogador+=1
        print('Parabéns você ganhou!')
    else:
        contador_comp+=1
        print('Você perdeu!')
    print(f'-Você ganhou: {contador_jogador}\n-Computador ganhou: {contador_comp}\n-Empates: {contador_emp}')
    resposta=input('Deseja continuar(S/N)').lower().strip()
    if resposta=='n':
        break
    elif resposta=='s':
        print('Então vamos de novo.')
    else:
        print('Opção inválida, tente novamente')
        continue
print('>>>>>>>PLACAR FINAL<<<<<<<')
print(f'Jogador: {contador_jogador}\nComputador: {contador_comp}\n Empates: {contador_emp}')
if contador_jogador>contador_comp:
    print('Você ganhou, parabéns!')
elif contador_comp>contador_jogador:
    print('Você foi derrotado!')
else:
    print('Empate, assim ninguém perde.')