aluno=input('Digite o nome do aluno:')
p1=float(input('Digite a nota da primeira prova: '))
p2=float(input('Digite a nota da segunda prova: '))
m=(p1+p2)/2
if m>=7:
    print(f'Parabens {aluno}! você foi aprovado')
elif m>=5:
    print(f'{aluno} você precisa estudar mais, está em recuperação')
else:
    print(f'{aluno} você foi reprovado')