nome=input('Qual o seu nome?')
peso=float(input('Qual o seu peso?'))
altura=float(input('Qual a sua altura?'))
imc=peso/altura**2
print(f'{nome} seu IMC é de {imc:.2f}')
if imc<18.5:
    print('Você esta abaixo do peso')
elif imc<24.9:
    print('Voce esta no peso ideal')
elif imc<29.9:
    print('Você esta com sobrepeso')
elif imc<34.9:
    print('Você esta com obesidade grau I')
elif imc<39.9:
    print('Você esta com obesidade grau II')
else:
    print('Você esta com obesidade grau III')
