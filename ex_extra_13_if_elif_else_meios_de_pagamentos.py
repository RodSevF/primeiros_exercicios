import time
nome=input('Digite seu nome: ')
valor_compra=(float(input('Valor compra: ')))
print('''Opções de pagamento:
[1] Dinheiro/Pix
[2] Cartão Débito
[3] Cartão Credito''')
pagamento=int(input('Informe o meio de pagamento:'))
print('Processando...')
time.sleep(2)
print(f'Valor da compra: R${valor_compra:.2f}')
if pagamento==1:
    print('Forma de pagamento: Dinheiro/Pix')
    if valor_compra <=100:
        desconto=valor_compra-(valor_compra*0.95)
        valor_total=valor_compra - desconto
        print(f'Desconto: R${desconto:.2f}')
        print(f'Valor total da compra: R${valor_total:.2f}')
    else:
        desconto=valor_compra-valor_compra*0.90
        valor_total=valor_compra-desconto
        print(f'Desconto: R${desconto:.2f}')
        print(f'Valor total da compra: R${valor_total:.2f}')
elif pagamento==2:
    print('Forma de pagamento: Cartão Débito')
    if valor_compra>200:
        desconto=valor_compra-valor_compra*0.95
        valor_total=valor_compra-desconto
        print(f'Desconto: R${desconto:.2f}')
        print(f'Valor total da compra: R${valor_total:.2f}')
    else:
        desconto=0
        print('Desconto: Sem desconto')
        print(f'Valor total da compra: R${valor_compra:.2f}')
elif pagamento==3:
    print('Forma de pagamento: Cartão Credito')
    if valor_compra>300:
        desconto=valor_compra*1.10-valor_compra
        valor_total=desconto+valor_compra
        print(f'Acréscimo: R${desconto:.2f}')
        print(f'Valor total da compra: R${valor_total:.2f}')
    else:
        print('Desconto: Sem desconto')
        print(f'Valor total da compra: R${valor_compra:.2f}')
else:
    print('Opção inválida, tente novamente.')