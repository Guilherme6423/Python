nome_completo = 'Gabriel Casemiro'
nome_completo_aspas= ''' Gabriel
Casemiro '''
nome= 'Gabriel'
sobrenome= 'Casemiro'

print('Nome completo (1a forma):', nome_completo)
print('Nome completo (2a forma):' + nome_completo)
print('Nome completo (3a forma):' +'Gabriel' + 'Casemiro')
print('Nome completo (4a forma):' + 'Gabriel', 'Casemiro' )
print('Nome completo (5a forma):', nome_completo_aspas)

print('Nome completo (7a forma): %s' % nome_completo)
print('Nome completo (8a forma): %s %s '% (nome_completo))
print('Nome completo (9a forma): {nome} {sobrenome}')
print('Nome completo (9a forma): {} {}'.format (nome, sobrenome))