import requests 

API_URL="https://jsonplaceholder.typicode.com/users"

def obtener_usuarios_api():
    reponse = requests.get(API_URL, timeout=10)
    if reponse.status_code == 200:
        return reponse.json()
    else:
        return []