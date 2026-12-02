lista_vendas=[1000,500,800,1500,2000,2300]
lista_funcionarios=['ana','bruno','caio','rodrigo','fernanda','rogerio']
meta=1200
percentual_bonus=0.1
for funcionarios, vendas in zip(lista_funcionarios, lista_vendas):
    if vendas>=meta:
        bonus=vendas*percentual_bonus
        print(f'O bonus de venda do funcionário {funcionarios} foi de R${bonus}')
    else:
        bonus=0
        print(f'Os funcionario {funcionarios} Não possui bonus')

