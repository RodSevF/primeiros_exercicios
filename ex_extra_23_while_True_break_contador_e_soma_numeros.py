soma=0
contador=0
while True:
    numero=(int(input(f'Digite um número: ')))
    if numero==0:
        break
    soma+=numero
    contador+=1
print(f'Você digitou {contador} e a soma de todos os números digitados é {soma}')