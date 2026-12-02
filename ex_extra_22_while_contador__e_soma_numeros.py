numero=1
soma=0
contador=0
while numero!=0:
    numero=(int(input(f'Digite um número: ')))
    #para ele não contabilizar o zero,devo criar o if, como na linha abaixo:
    if numero!=0:
        contador+=1
        soma+=numero
print(f'Você digitou {contador} números, a soma de todos eles é {soma}')