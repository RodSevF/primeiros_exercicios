primeiro=int(input('Digite o primeiro termo: '))
razao=int(input('Digite a razao: '))
decimo=primeiro+(10-1)*razao
for a in range(primeiro, 10, razao):
    print(f'{a}', end='->')
print('FIM')