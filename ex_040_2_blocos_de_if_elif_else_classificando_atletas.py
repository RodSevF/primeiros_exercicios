import time
print('-=-'*20)
print('Confedercao de Natacao')
print('-=-'*20)
print('Cadastro de atleta')
nome=(input('Digite o nome do atleta: '))
idade=int(input('Digite a idade do atleta:'))
print('-=-'*20)
print(f'•Atleta {nome}')
print(f'•Idade {idade}')
if idade<=9:
    print('•Categoria Mirim')
elif idade<=14:
    print('•Categoria Infantil')
elif idade<=19:
    print('•Categoria Junior')
elif idade<=20:
    print('•Categoria Senior')
else:
    print('•Categoria Master')
dados=input('Você confirma os dados Sim/Nao? ').strip().lower()
if dados=='sim':
    print('Carregando dados...')
    time.sleep(3)
    print('Cadastro efetuado com sucesso')
elif dados in ('nao', 'não'):
    print('Favor reinicie o cadastro')
else:
   print('Não foi possivel efetuar seu cadastro.')