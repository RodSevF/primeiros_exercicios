nome=input("Digite seu nome?")
regiao=input("Digite o nome do seu estado:").strip().lower()
compra=float(input("Digite o valor do compra:"))
if regiao=='sul':
    frete=15.00
elif regiao=='norte':
    frete=20.00
elif regiao=='leste':
    frete=10.00
else:
    print('Desculpe! região não atendida.')
    exit()
print(f'Ola {nome}, o frete para a sua reigão sai por {frete:.2f}, o valor total da sua com fica R${compra+frete:.2f}')