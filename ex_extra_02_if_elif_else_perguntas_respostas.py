pergunta=input('Você gostaria de almoçar comigo? (sim/nao): ').lower()
if pergunta=='sim':
    print('Que otimo, depois marcamos então. ')
elif pergunta=='nao':
    print('Ok, desculpe incomodar')
else:
    print('Não entendi sua resposta, tente novamente, responda somente sim ou nâo')