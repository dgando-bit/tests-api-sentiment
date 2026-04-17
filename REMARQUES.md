- Persistance des logs, 
J'ai choisis un montage de volume par fichier (./logs/api_test.log) avec une préparation en amont via le script setup.sh.
En effet l'utilisation de `chmod 666` dans le script de démarrage garantit que les processus `root` à l'intérieur des conteneurs peuvent écrire dans le fichier créé par l'utilisateur ubuntu sur l'hôte, évitant ainsi les erreurs de type "Permission Denied".

- Architecture (Docker Compose) : imposée par le sujet