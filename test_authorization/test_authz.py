import os, requests, sys

# Arguments
username = sys.argv[1] if len(sys.argv) > 1 else 'alice'
password = sys.argv[2] if len(sys.argv) > 2 else 'wonderland'
endpoint = sys.argv[3] if len(sys.argv) > 3 else 'v1/sentiment'
sentence = sys.argv[4] if len(sys.argv) > 4 else 'I love Docker'

api_address = os.environ.get('API_ADDR', 'api')
api_port = 8000

try:
    r = requests.get(
        url=f'http://{api_address}:{api_port}/{endpoint}',
        params={'username': username, 'password': password, 'sentence': sentence},
        timeout=5
    )
    status_code = r.status_code
except Exception as e:
    print(f"Erreur : {e}")
    sys.exit(1)

output = f'''
============================
    AUTHORISATION TEST
============================

Test sur endpoint: /{endpoint}
Utilisateur: {username}
Code reçu: {status_code}
Résultat: {"SUCCESS" if status_code == 200 else "DENIED"}
---
'''
print(output)

# Enregistrement dans le log si LOG=1
if os.environ.get('LOG') == '1':
    with open('api_test.log', 'a') as file:
        file.write(output)