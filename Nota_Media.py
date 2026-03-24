a = int(input('Digite a primeira Nota: '))
b = int(input('Digite a segunda Nota: '))
c = int(input('Digite a terceira Nota: '))
d = int(input('Digite a quarta Nota: '))

resultado = a + b + c + d 

media = resultado / 4


if media >= 6:
  print('Aprovado')

elif media >= 5:
  print('Fazer recuperação')

else:
  print('Reprovado')

print('media', media)  

