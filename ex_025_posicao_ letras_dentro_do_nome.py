nome=str(input('Digite uma nome: ')).strip().lower()
print(f'A letra A aparece {nome.count('a')} vezes na primeira frase')
print(f'Primeira letra A apareceu na posição {nome.find('a')+1}')
print(f'A ultima letra A apareceu na posição {nome.rfind('a')+1}')