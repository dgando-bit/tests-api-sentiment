#!/bin/bash

echo "--- Préparation du dossier de logs ---"
mkdir logs
touch logs/api_test.log
chmod 666 logs/api_test.log

echo "--- Construction des images de test ---"
docker compose build

echo "--- Lancement du pipeline de tests ---"
docker compose up 

echo "--- Tests terminés. Consultez logs/api_test.log pour les résultats ---"