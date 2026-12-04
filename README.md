# Architecture Conteneurisée Securité Applicative
CR380 Virtualisation, Polytechnique Montréal. 
Martin Nguetsop, Catherine Brousseau, Mathieu Croisetière et Michel Arno Toumfeu. 
Déploiement et durcissement d'une infrastructure multi-tiers moderne combinant Flask, le serveur WSGI Gunicorn et PostgreSQL sous Docker Compose.

## Démarrage et validation

1. Copier `.env.exemple` vers `.env` et définir un mot de passe.
2. Lancer la pile : `docker compose up -d --build`
3. Tester l'API sur `http://localhost:8080/` et `http://localhost:8080/notes`.
