import requests


url = 'http://127.0.0.1:5000/api/vendedores'

response = requests.get(url)
dados = response.json()

for dado in dados:
  print(f'{dado['id']} - {dado['nome']}')
