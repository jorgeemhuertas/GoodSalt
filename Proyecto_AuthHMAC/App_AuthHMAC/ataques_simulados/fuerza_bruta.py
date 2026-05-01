import requests

url = "http://localhost:8000/login/"
username = "admin"
common_passwords = ["123456", "admin", "qwerty", "usuario123", "contraseña_segura"]

for pwd in common_passwords:
    response = requests.post(url, data={
        "username": username,
        "password": pwd
    })

    if "dashboard" in response.url:
        print(f"✅ Contraseña encontrada: {pwd}")
        break
    else:
        print(f"❌ Falló con: {pwd}")
