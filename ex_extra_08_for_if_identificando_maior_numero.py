maior=0
for par in range(1, 21):
    if par%2==0:
        print(par)
        if maior<par:
            maior=par
print(f'O maio numero par encontrado é {maior}')