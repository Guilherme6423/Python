print('Exemplo de importação de um modulo padrão ')
import math 

raiz_quadrada = math.sqrt (25)
print(f'A raiz quadrada de 25 é {raiz_quadrada}')

print('Exemplo de criação de um modulo personalizado')
from meu_modulo import saudacao, dobro

mensagem = saudacao ('Gabriel')
Resultado_dobro = dobro (5)
print(mensagem)
print(f'O dobro de 5 é {Resultado_dobro}')
