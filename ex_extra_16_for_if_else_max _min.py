lista=[15,8,-4,23,0,-9,12,5,-1,30]
soma_total=0
media_total=0
contador_par=0
soma_par=0
contador_impar=0
soma_impar=0
maior_numero=lista[0]
menor_numero=lista[0]
for num in lista:
    soma_total += num
    if num%2==0:
        contador_par+=1
        soma_par+=num
    else:
        contador_impar+=1
        soma_impar+=num
    if maior_numero < num:
        maior_numero = num
    if menor_numero>num:
        menor_numero=num
media_total=soma_total/len(lista)
print('\033[31m-----Média de Todos os Números-----\033[0m')
print(f'A media de todos os números digitados é {media_total:.2f}')
print('\033[31m-----Números Pares-----\033[0m')
print(f'Foram encontrados {contador_par} números pares')
print(f'A soma dos números pares é {soma_par}')
print('\033[31m-----Números Impares-----\033[0m')
print(f'Foram encontrados {contador_impar} números impares')
print(f'A soma dos números impares é {soma_impar}')
print('\033[31m-----Maior e Menor Números-----\033[0m')
print(f'O maior número da lista é {maior_numero}')
print(f'O menor número da lista é {menor_numero}')