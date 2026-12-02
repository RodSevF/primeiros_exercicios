contador_vogais=0
contador_consoantes=0
while True:
    digito=str(input('Digite uma letra, quando quiser parar, \né só digitar sair: ')).strip().lower()
    if digito=='sair':
        print('>>>>>Programa encerrado<<<<')
        break
    elif len (digito)>1:
       print('Digite somente uma letra.')
       print('-=-'*20)
       continue
    elif digito.isalpha():
        if digito in ('aeiouáéíóúâêôãõà'):
            contador_vogais+=1
            print('-=-'*20)
        else:
            contador_consoantes+=1
            print('-=-'*20)
    else:
        print('O que você digitou não é uma letra')
        print('-=-'*20)
print(f'Você digitou {contador_vogais} vogais')
print(f'Você digitou {contador_consoantes} consoantes')