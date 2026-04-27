print('Importação e uso de um modulo de terceiros')
import requests

url = 'http://www.bancocn.com'
response = requests.get (url)
print(f'Solicitação HTTP para {url} retornou o status {response.status_code}')