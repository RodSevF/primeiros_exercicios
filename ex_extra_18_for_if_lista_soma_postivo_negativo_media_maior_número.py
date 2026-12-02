soma_total=0
media_total=0
contador_positivo=0
soma_positivos=0
contador_negativo=0
soma_negativos=0
lista=[12, -5, 8, -3, 20, 7, -10, 4]
maior_numero=lista[0]
menor_numero=lista[0]
for num in lista:
    soma_total+=num
    if num>=0:
        contador_positivo+=1
        soma_positivos+=num
    if num<0:
        contador_negativo+=1
        soma_negativos+=num
    if num>maior_numero:
        maior_numero=num
    if num<menor_numero:
        menor_numero=num
media_total+=soma_total/8
print('\033[31m-----Total Números-----\033[0m')
print(f'A soma de todos os números é {soma_total}')
print(f'A média de todos o números é {media_total:.2f}')
print('\033[31m-----Números Positivos-----\033[0m')
print(f'Temos {contador_positivo} números positivos')
print(f'A soma dos números positivos é {soma_positivos}')
print('\033[31m-----Números Negativos-----\033[0m')
print(f'Temos {contador_negativo} números negativos')
print(f'A soma dos numeros negativos é {soma_negativos}')
print('\033[31m-----Maior e Menor-----\033[0m')
print(f'O maior número da lista é {maior_numero}')
print(f'O menor numero da lista é {menor_numero}')