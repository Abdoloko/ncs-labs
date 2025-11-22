# Python Exercises – Cybersecurity Learning

Ce dépôt contient une série d’exercices Python réalisés dans le cadre de mon apprentissage en cybersécurité et programmation orientée objet. Chaque exercice illustre un concept clé : classes, méthodes, propriétés, gestion de fichiers, et utilisation de GitHub.

## 📂 Structure des labs
python-exercises/
├── carnet/
│ ├── contact.py
│ └── carnet.py
├── cercle/
│ ├── cercle.py
│ └── test_cercle.py
├── compteur_page/
│ ├── compteur_page.py
│ └── test_compteur.py
├── article/
│ ├── article.py
│ └── inventaire.py
├── journal/
│ ├── journal.py
│ └── test_journal.py
├── convertisseur/
│ ├── convertisseur.py
│ └── test_convertisseur.py
└── README.md


## 📘 Exercices inclus

1. **Compteur de visites de pages** (`CompteurPage`)  
   - Attributs de classe et d’instance  
   - Méthode pour incrémenter les visites  
   - Affichage des statistiques

2. **Gestion d’inventaire d’articles** (`Article`)  
   - Calcul de la valeur du stock  
   - Affichage formaté  
   - Méthode d’approvisionnement avec journalisation

3. **Carnet d’adresses minimal** (`Contact` & `Carnet`)  
   - Gestion d’une liste d’objets  
   - Propriétés, recherche insensible à la casse  
   - Nombre de contacts en lecture seule

4. **Classe Cercle** (`Cercle`)  
   - Propriétés pour sécuriser l’accès aux attributs  
   - Calcul du périmètre et de la surface  
   - Méthode pour agrandir le rayon

5. **Journal de tâches** (`JournalTaches`)  
   - Utilisation de `with` pour gestion automatique des fichiers  
   - Enregistrement des tâches horodatées  
   - Lecture de l’historique en ordre inverse

6. **Convertisseur de devises** (`Convertisseur`)  
   - Méthodes statiques et de classe  
   - Conversion EUR ↔ DH  
   - Mise à jour dynamique du taux de change

## 🚀 Comment utiliser

1. Cloner le dépôt :

```bash
git clone https://github.com/Abdoloko/ncs-labs.git
cd python-exercises


Naviguer dans le dossier de l’exercice souhaité et exécuter le script de test. Par exemple :

cd cercle
python test_cercle.py

🛠️ Technologies et concepts utilisés

Python 3.x

Programmation orientée objet : classes, méthodes, propriétés

Gestion de fichiers (with, lecture/écriture)

Attributs de classe vs instance

Méthodes statiques et de classe

Git et GitHub pour versionnage et collaboration