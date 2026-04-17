import os
import requests
import sys

# Arguments récupérés via la ligne de commande Docker
username = sys.argv[1] if len(sys.argv) > 1 else 'alice'
password = sys.argv[2] if len(sys.argv) > 2 else 'wonderland'
endpoint = sys.argv[3] if len(sys.argv) > 3 else 'v1/sentiment'
sentence = sys.argv[4] if len(sys.argv) > 4 else 'life is beautiful'

# Configuration de l'URL
api_address = os.environ.get('API_ADDR', 'api')
api_port = 8000
url = f'http://{api_address}:{api_port}/{endpoint}'

try:
    # Envoi de la requête GET
    r = requests.get(
        url=url,
        params={
            'username': username,
            'password': password,
            'sentence': sentence
        },
        timeout=5
    )
    status_code = r.status_code
    
    # On décode le JSON pour voir le résultat de l'analyse (ex: {"sentiment": "positive"})
    if status_code == 200:
        resultat_api = r.json()
    else:
        resultat_api = f"Erreur: {r.text}"

except Exception as e:
    print(f"Erreur de connexion à l'API : {e}")
    sys.exit(1)

# Formatage de la sortie
output = f'''
=================================
      CONTENT TEST
=================================
Utilisateur : {username}
Phrase testée : "{sentence}"
Endpoint      : /{endpoint}

Code Statut   : {status_code}
Réponse JSON  : {resultat_api}
=================================
'''

print(output)

# Enregistrement dans le log si LOG=1
if os.environ.get('LOG') == '1':
    with open('api_test.log', 'a') as file:
        file.write(output)