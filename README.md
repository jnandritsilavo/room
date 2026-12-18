# Système de Réservation de Salles Universitaires

## Description
Ce projet est une application web permettant aux étudiants et enseignants de réserver des salles dans une université. L'administrateur peut gérer les salles et superviser les réservations. L'application est construite avec **Flask** pour le backend et **HTML/CSS/Bootstrap** pour le frontend.

## Fonctionnalités
- ✅ Inscription et connexion des utilisateurs (sessions **Flask-Login**, mots de passe chiffrés avec **bcrypt**)
- ✅ Rôles **Étudiant** et **Enseignant** à l'inscription (le rôle **Administrateur** n'est pas proposé publiquement)
- ✅ Tableau de bord : liste des salles et des réservations de l'utilisateur
- ✅ Interface simple avec Bootstrap

## Technologies Utilisées
- **Backend** : Flask, Flask-Login, Flask-SQLAlchemy, Flask-Bcrypt
- **Base de Données** : SQLite (peut être remplacée par MySQL)
- **Frontend** : HTML, CSS, Bootstrap
- **Versionnement** : Git, GitHub

## Installation
### 1. Cloner le dépôt
```sh
git clone https://github.com/jnandritsilavo/room.git
cd room
```

### 2. Créer un environnement virtuel et installer les dépendances
```sh
python -m venv venv
source venv/bin/activate  # Sur Windows : venv\Scripts\activate
pip install -r requirements.txt
```

### 3. Démarrer l’application
Définissez d'abord une clé secrète, sinon une clé aléatoire est créée à chaque démarrage et les sessions se ferment au redémarrage :
```sh
export SECRET_KEY="une-longue-valeur-aleatoire"  # Sur Windows : set SECRET_KEY=...
python app.py
```
L’application sera accessible à l’adresse : [http://127.0.0.1:5000](http://127.0.0.1:5000)

## Routes
```plaintext
Méthode    | Route       | Description
-----------|-------------|--------------------------------------------
GET        | /           | Page d'accueil
GET, POST  | /register   | Inscription d'un utilisateur
GET, POST  | /login      | Connexion (session)
GET        | /dashboard  | Salles et réservations (connexion requise)
GET        | /logout     | Déconnexion
```

## Améliorations Futures
- 📩 Ajout des notifications par email
- ⚛️ Interface utilisateur plus avancée avec Vue.js/React
- 📅 Réservation de salles par date et heure, et annulation
- 🛠️ Espace administrateur pour gérer les salles

## Auteur
👨‍💻 Développé par **Jean Narivelo**


## License

Released under the MIT License. See [LICENSE](LICENSE).
