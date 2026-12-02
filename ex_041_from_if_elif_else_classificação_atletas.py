from datetime import date
print('-=-'*20)
print('Confedercao de Natacao')
print('-=-'*20)
print('Cadastro de atleta')
atual=date.today().year
nome=(input('Digite o nome do atleta: '))
nascimento=int(input('Digite o ano de nascimento do atleta: :'))
idade=atual-nascimento
print('-=-'*20)
print(f'•Atleta {nome}')
print(f'•Idade {nascimento}')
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