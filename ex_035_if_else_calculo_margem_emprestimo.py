import time
print('-=-'*20)
print('Simulador de financiamento')
print('-=-'*20)
nome=(input('Digite seu nome: '))
salario=float(input('Digite seu salario:R$ '))
valor_imovel=float(input('Digite o valor do imovel:R$ '))
parcela=int(input('Digite a quantidade de vezes que deja fazer: '))
valor_parcela=valor_imovel/parcela
procentagem_salario=(valor_parcela/salario)*100
if procentagem_salario<=30:
    print('Parabens! seu financiamento foi aprovado!')
    print('Carregando condições...')
    time.sleep(2)
    print(f'Valor do imovel: R${valor_imovel:.2f}')
    print(f'Parcelas: {parcela}')
    print(f'Valor da parcela: {valor_parcela:.2f}')
else:
    print('Financiamento não aprovado!')
