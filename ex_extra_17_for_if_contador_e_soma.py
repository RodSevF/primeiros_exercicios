soma=0
contador=0
for num in range(1, 21):
    if num%2==0:
        print(num)
        soma+=num
        contador+=1
print(f'Ao todo foram encontrados {contador} e a soma deles é {soma}')