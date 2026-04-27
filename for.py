print('For utilizando lista')
lista = [1, 2, 3, 4, 5]
for elemento in lista:
    print(elemento)

print ('For utilizando tupla')
tupla = (1, 2, 3, 4, 5)
for elemento in tupla:
    print(elemento)
    
pessoa = {'Nome': 'João', 'idade': 30, 'cidade': 'São Paulo'}
print('For utilizado dicionario - chaves')
for chave in pessoa.keys():
 print(chave)

print('Utilizando a funçao range()')
for numero in range(5):
 print('Numero:', numero)
 
print('Utilizando a função range() com len')
lista = [1, 2, 3, 4, 5]
for indice in range(0, len(lista)):
   if indice == 3:
      lista [indice] = 5
   else: lista [indice] = 0
   print(lista)
#enumetrate ()
lista_enumerate = ['a', 'b', 'c']
for indice, valor in enumerate(lista_enumerate):
   print(f'{indice}: {valor}')
   if indice == 1:
      print('Indice 1')