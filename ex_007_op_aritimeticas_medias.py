alu=input('Digite o nome do aluno:')
trab1=float(input('Digite o valor do primeiro trabalho (o à 50):'))
trab2=float(input('Digite o valor do segundo trabalho (o à 50:'))
test=float(input('Digite o valor do teste: (0 à 70)'))
prova=float(input('Digite o valor do prova (0 à 130:'))
med=(trab1+trab2+test+prova)/3
print('A media do {} é {:.2f}'.format(alu,med))