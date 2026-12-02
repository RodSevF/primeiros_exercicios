cliente=input('Digite seu nome: ')
card=input('Digite a cor do seu cartão:').strip().lower()
if card=='bronze':
    desconto=5
elif card=='prata':
    desconto=10
elif card=='ouro':
    desconto=15
else:
    print('Categoria invalida, nenhum desconto aplicado')
    exit()
print(f'Ola {cliente}! é um prazer ter você com a gente, saiba que por ser um cliente {card}, e seu desconto é de {desconto}%')