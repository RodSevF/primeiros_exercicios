import sys
valor=float(input('Digite o valor da sua compra: '))
print('''Digite a forma de pagameto:
[1] Dinheiro/Pix
[2] Cartão
[3] Parcelado''')
pagamento=int(input('Digite o numero referente ao meio de pagamento:'))
if pagamento in (1, 2, 3):
    print('Obrigado pelas informaçoes, processando...')
    print(f'Valor original da sua compra R$ {valor:.2f}')
else:
    print('Meio de pagamento invalido.')
    sys.exit()
if pagamento==1:
    if valor<=100:
        valor_final=valor*0.95
        desconto=valor-valor_final
        print(f'Desconto de R${desconto:.2f}')
    else:
        valor_final=valor*0.90
        desconto=valor-valor_final
        print(f'Desconto de R${desconto:.2f}')
elif pagamento==2:
    if valor<=200:
        valor_final=valor*1
        print('Você não obteve desconto')
    else:
        valor_final=valor*0.95
        desconto=valor-valor_final
        print(f'Desconto de R${desconto:.2f}')
elif pagamento==3:
    if valor<=300:
        valor_final=valor*1
        print('Você não obteve desconto')
    else:
        valor_final=valor*1.10
        acrescimo=valor_final-valor
        print(f'Compras acima de R$300,00 parceladas geram um acrescimo de 10%, por este motivo, sua compra teve um acrescimo de R$ {acrescimo:.2f}')
print(f'Valor final da compra R$ {valor_final:.2f}')