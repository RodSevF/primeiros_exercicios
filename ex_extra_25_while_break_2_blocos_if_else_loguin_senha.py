nome=input('Digite seu nome:')
loguin_salvar=input('Digite seu loguin: ')
senha_salvar=input('Digite sua senha: ')
loguin=0
senha=0
contador=0
print('Loguin e senha cadastrados com sucesso')
while senha!=senha_salvar or loguin!=loguin_salvar:
    loguin=input('Digite seu loguin: ')
    senha=input('Digite sua senha: ')
    contador+=1
    if loguin!=loguin_salvar or senha!=senha_salvar:
        print('Loguin ou senha invalidos.')
        if contador==3:
            print('Sua senha foi bloqueada')
            break
        print('-=-'*20)
print('-=-'*20)
if loguin_salvar==loguin and senha_salvar==senha:
    print('Loguin efetuado com sucesso')
    print(f'Ola {nome}, seja muito bem vindo')
else:
    print('Contate o Administrador para correção')