soma=0
cont=0
for a in range(1, 7):
    num=int(input(f'Digite o {a}º numero: '))
    if num%2==0:
        soma+=num
        cont+=1
print(f'Foram digitados {cont} numeros pares')
print(f'A soma de todos os {cont} numeros pares é = {soma}')
