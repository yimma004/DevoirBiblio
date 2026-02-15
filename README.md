# ExamenBiblio - Demo

Mini-projet de démonstration pour pagination simple des livres.

Instructions rapides:

1. Créez un environnement virtuel et installez les dépendances:

```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

2. Appliquez les migrations et lancez le serveur:

```bash
python manage.py migrate
python manage.py runserver
```

3. Ouvrez `http://127.0.0.1:8000/livres/` pour voir la liste paginée.
