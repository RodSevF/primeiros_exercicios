palavra=input('Digite uma palavra: ').strip().lower()
contador=0
for a in palavra:
    print(a, end='-')
    contador+=1
print(f'\nA palavra digitada possui {contador} letras')

