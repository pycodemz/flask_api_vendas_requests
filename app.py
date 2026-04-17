import requests


url = 'https://flask-api-vendas.onrender.com/api/vendedores'

response = requests.get(url)
dados = response.json()

for dado in dados:
  print(f'{dado['id']} - {dado['nome']}')
