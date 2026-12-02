print('-=-'*20)
print('Analizador de Triangulos')
print('-=-'*20)
n1=float(input('Primeiro seguimento: '))
n2=float(input('Segundo seguimento: '))
n3=float(input('Terceiro seguimento: '))
if n1<n2+n3 and n2<n1+n3 and n3<n1+n2:
    print('Os seguimentos podem formar triangulos')
else:
    print('Os seguimentos não podem formar triangulos')