media=0
soma=0
soma_pares=0
media_pares=0
contador_par=0
soma_impares=0
media_impares=0
contador_impar=0
for n in range(1, 7):
    numero=int(input(f'Digite o {n}° numero: '))
    soma+=numero
    media=soma/n
    if numero %2==0:
        contador_par+=1
        soma_pares+=numero
        media_pares=soma_pares/contador_par
    if numero %2!=0:
        contador_impar+=1
        soma_impares+=numero
        media_impares=soma_impares/contador_impar
print(f'A somas de todos os números é {soma}')
print(f'A média de todos os números digitados é {media:.2}')
print(f'Foram digitados {contador_par} números pares')
print(f'A soma dos números pares é {soma_pares}')
print(f'A média dos numeros pares é {media_pares:.2f}')
print(f'Foram digitados {contador_impar} números impares')
print(f'A soma dos números impares é {soma_impares}')
print(f'A média dos números impares é {media_impares:.2f}')
