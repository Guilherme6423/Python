minha_lista = [1, 2, 3, 4, 5,'Rocketseat', True,False ]


print('minha lista de exemplo: ', minha_lista)

#Exibindo a lista
minha_lista [0] = 'Python'
print('Minha lista[0]: ', minha_lista[0])
print('Minha lista[5]: ', minha_lista[5])
print('Minha lista[1:7]: ',minha_lista[1:7])
print('Minha lista[:6]: ', minha_lista[:6])
print('Minha lista[2:]: ',minha_lista[2:])

minha_lista.append(6)
print('Apos append(6):', minha_lista)

#metodo index 
indice = minha_lista.index(6)

#metodo insert: Insere um elemento em um índice especifico
minha_lista.insert (2, 10)
print('Após o insert (2,10)', minha_lista)

#metodo pop
elemento_removido = minha_lista.pop(3)
print('Elemento removido:', elemento_removido)
print ('Apos pop(3): ', minha_lista)

#metodo remove
minha_lista.remove(True)
print('Apos remove(True):', minha_lista)

#Metodo sort
#print('apos o sort')