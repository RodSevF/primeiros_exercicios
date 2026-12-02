contador=0
palavra=(input('Digite uma palavra: '))
letra=input('Digite uma letra: ')
for a in palavra:
    if a==letra:
        contador+=1
print(f'A letra {letra} foi encontrada {contador} vezes')