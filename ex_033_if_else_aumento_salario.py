nome=str(input('Digite seu nome: '))
salario=float(input(f'Ola {nome}, Digite seu salario: '))
if salario <= 1250:
    aumento=salario*1.15
    print(f'{nome} seu novo sálario é {aumento:.2f}')
else:
    aumento=salario*1.10
    print(f'{nome} seu novo salario é {aumento:.2f}')
