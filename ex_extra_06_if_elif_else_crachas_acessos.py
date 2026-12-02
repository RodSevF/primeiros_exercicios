nome=input('Digite seu nome: ')
cracha=input('Digite a cor do seu cracha: ').strip().lower()
if cracha=='verde':
    acesso='areas comuns'
elif cracha=='azul':
    acesso='areas comuns e aos escritórios'
elif cracha=='vermelho':
    acesso='seu cracha te acesso liberado a tudo, incluindo servidores e diretoria'
else:
    acesso='nenhuma area, por favor contate a gerencia'
print(f'Olá {nome}! seu cracha de cor {cracha} da acesso a {acesso}.')