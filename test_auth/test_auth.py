import os
import requests
import sys

# On récupère les arguments passés en ligne de commande
# sys.argv[0] est le nom du script, sys.argv[1] le premier argument, etc.
username = sys.argv[1] if len(sys.argv) > 1 else 'alice'
password = sys.argv[2] if len(sys.argv) > 2 else 'wonderland'

# Définition de l'adresse de l'API via variable d'environnement
api_address = os.environ.get('API_ADDR', 'api')
api_port = 8000

# Requête dynamique
try:
    r = requests.get(
        url=f'http://{api_address}:{api_port}/permissions',
        params={'username': username, 'password': password},
        timeout=5
    )
    status_code = r.status_code
except Exception as e:
    print(f"Erreur de connexion : {e}")
    sys.exit(1)

output = f'''
============================
    AUTHENTICATION TEST
============================
request done at "/permissions"
| username="{username}"
| password="{password}"

Actual result = {status_code}
==> {"SUCCESS" if status_code == 200 else "FAILURE"}
'''

print(output)

# Enregistrement dans le log si LOG=1
if os.environ.get('LOG') == '1':
    with open('api_test.log', 'a') as file:
        file.write(output)