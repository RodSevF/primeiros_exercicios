num=int(input('Digite um numero inteiro: '))
print('''Escolha uma das bases para converção:
[1] Converter para binario
[2] Coverter para OCTAL
[3] Converter para Hexadecimal''')
opcao=int(input('Sua opcão:'))
if opcao == 1:
    print(f'{num} convertido para binario é igual a {bin(num)[2:]}')
elif opcao == 2:
    print(f'{num} convertifo para OCTAL é igual a {oct(num)[2:]}')
elif opcao == 3:
    print(f'{num} convertido para hexadecimal é igual a {hex(num)[2:]}')
else:
    print('Opção invalida, tente novamente.')