from datetime import date
print('-=-'*20)
print('Bem vindo ao Exercito Brasileiro')
print('-=-'*20)
nome=input('Digite seu nome: ')
atual=date.today().year
nasc=int(input('Digite o ano de nascimento: '))
idade=atual-nasc
print(f'Olá {nome}!')
print(f'Qem nasceu em {nasc} tem {idade} em {atual}')
if idade==18:
    print('Você tem que se alistar imediatamente')
elif idade<18:
    saldo=18-idade
    print(f'Você inda não tem 18 anos, ainda faltam {saldo} anos para o alistamento ')
elif idade>18:
    saldo=idade-18
    print(f'Você já deveria ter se alistado há {saldo} anos')