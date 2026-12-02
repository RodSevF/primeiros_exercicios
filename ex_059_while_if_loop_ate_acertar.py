sexo=''
while sexo!='m' and sexo!='f':
    sexo=input('Digite seu sexo[M/F]: ').strip().lower()
    if sexo!='m' and sexo!='f':
        print('Opção inválida, tente novamente!')
print('Cadastro realizado com sucesso!')
