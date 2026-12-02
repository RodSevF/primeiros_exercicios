valor=float(input('Digite o valor do produto:'))
print('''Qual o meio de pagamento:
[1] A vista
[2] A vista no cartão
[3] Parcelado 2x
[4] Parcelado 3x ou mais''')
opcao=int(input('Qual o meio de pagamento: '))
if opcao==1:
    valor_total=valor*0.90
    print('Pagamento à vista tem 10% de desconto')
    print(f'Sua compra sai por R${valor_total:.2f}')
elif opcao==2:
    valor_total=valor*0.95
    print('Compras a vista no cartão tem 5% de desconto.')
    print(f'Sua compra sai por R${valor_total:.2f}')
elif opcao==3:
    print(f'Valor total R${valor:.2f}')
elif opcao==4:
    valor_total=valor*1.20
    print('Compras parceladas mais de 2x tem um acrescimo de 20% de juros')
    print(f'Sua compra sai por R${valor_total:.2f}')
else:
    print('Opção invalida, tente novamente')