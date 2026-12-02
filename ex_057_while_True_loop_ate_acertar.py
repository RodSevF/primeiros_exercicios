while True:
    sexo=input('Digites seu sexo [M/f}: ').strip().lower()
    if sexo=='m' or sexo=='f':
        break
    print('Opção invalida, tente novamente')
print('Cadastro realizado com sucesso')