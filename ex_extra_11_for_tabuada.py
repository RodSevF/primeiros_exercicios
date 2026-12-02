numero=int(input('Digite um número: '))
for n in range(1, 11):
    print(f'{numero}X{n}={numero*n}')
print('<<<<<<<<De traz para frente>>>>>>>>')
for n in range(10, 0, -1):
    print(f'{numero}X{n}={numero*n}')