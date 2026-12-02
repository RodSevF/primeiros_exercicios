nome=input('Digite seu nome: ')
loguin=input('Digite seu loguin: ')
senha=input('Digite sua senha: ')
print(f'Olá {nome}, seu loguin e senha foram cadastrados com sucesso')
teste_loguin=input('Digite seu loguin: ')
teste_senha=input('Digite sua Senha: ')
if loguin==teste_loguin and senha==teste_senha:
   print(f'Bem vindo {nome}! seu acesso foi leberado')
else:
    print('Loguin ou senha invalidos, acesso negado')