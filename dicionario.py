pessoa = {'nome': 'João,', 'idade': 30, 'cidade' : 'São Paulo'}
print (pessoa)

print ('Nome:', pessoa ['nome'])
print('idade:', pessoa['idade'])
print ('cidade:', pessoa ['cidade'])

pessoa ['sobrenome'] = 'Silva'
print ('sobrenome:', pessoa ['sobrenome'])

pessoa ['idade'] = 31
print ('Idade atualizada', pessoa ['idade'])

#removendo um par de chave-valor

del pessoa ['sobrenome']
print('Meu dicionario de exemplo', pessoa)

#metodos: Key(), values (), intems()
chave = list (pessoa.keys())
print ('Chaves do dicionario:', chave)
print ('Primeira chave:', chave [0])
 
 #metodos values 
valores = list(pessoa.values())
print('Valores do dicionarios:', valores)
print('Primeiro valor do dicionario', valores [0])

#metodos items 
items = list(pessoa.items())
print ('pares chave-valor do dicionario', items)
print ('primeira chave-valor: %s %s' %(items [0][0], items [0] [1]))