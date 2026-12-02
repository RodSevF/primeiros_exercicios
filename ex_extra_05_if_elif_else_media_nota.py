nome=input('Digite o nome do aluno:')
nota=float(input('Digite a nota do aluno:'))
if nota>=9:
    cla="'a'"
    elo='estão exelentes'
    aprep='aprovado'
elif nota>=7:
    cla="'b'"
    elo='estao muito boas'
    aprep='aprovado'
elif nota>=5:
    cla="'c'"
    elo='estao ruins'
    aprep='em recuperação'
elif nota>=4:
    cla="'d'"
    elo='estão péssimas'
    aprep='reprovado'
else:
    cla="'e'"
    elo='estão péssimas'
    aprep='reprovado com destaque negativo'
print(f'As notas do aluno {nome} {elo}, ele tirou nota {cla}, etá {aprep}.')