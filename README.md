# Architecture Conteneurisée & Sécurité Applicative

CR380 Virtualisation, Polytechnique Montréal.  
Martin Nguetsop, Catherine Brousseau, Mathieu Croisetière et Michel Arno Toumfeu.

Déploiement et durcissement d'une infrastructure multi-tiers combinant Flask, le serveur WSGI Gunicorn et PostgreSQL sous Docker Compose.

## Prérequis

- [Docker Desktop](https://www.docker.com/products/docker-desktop/) (ou Docker Engine avec le plugin **Docker Compose v2**)
- Git

*(Aucune installation locale de Python ou PostgreSQL n'est requise sur la machine hôte.)*

## Installation et démarrage

1. **Cloner le dépôt et accéder au répertoire :**
   ```bash
   git clone [https://github.com/CR380-Groupe08/Architecture-Conteneurisee-Securite-Applicative.git](https://github.com/CR380-Groupe08/Architecture-Conteneurisee-Securite-Applicative.git)
   cd Architecture-Conteneurisee-Securite-Applicative
   ```

2. **Configurer les variables d'environnement :**
   ```bash
   cp .env.exemple .env
   ```
   *(Optionnel : modifiez `POSTGRES_PASSWORD` dans `.env` avant le premier démarrage.)*

3. **Construire et démarrer les conteneurs :**
   ```bash
   docker compose up -d --build
   ```

## Validation et arrêt

- **État de l'API et connexion PostgreSQL :** `http://localhost:8080/`
- **Gestion des notes (`GET` / `POST`) :** `http://localhost:8080/notes`
- **Arrêter l'infrastructure :** `docker compose down` (ajouter `-v` pour réinitialiser le volume de données)
