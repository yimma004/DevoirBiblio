import os
import sys
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'examen_biblio.settings')
django.setup()

from biblio.models import Auteur, Livre, Emprunt


def seed_books():
    """Create a curated set of educational/professional books (authors and livres)."""
    mapping = {
        'Thomas H. Cormen': [
            ("Introduction to Algorithms", '9780262046305'),
        ],
        'Robert C. Martin': [
            ("Clean Code", '9780132350884'),
        ],
        'Erich Gamma, Richard Helm, Ralph Johnson, John Vlissides': [
            ("Design Patterns: Elements of Reusable Object-Oriented Software", '9780201633610'),
        ],
        'Ian Goodfellow': [
            ("Deep Learning", '9780262035613'),
        ],
        'Hal Abelson & Gerald Jay Sussman': [
            ("Structure and Interpretation of Computer Programs", '9780262510875'),
        ],
        'Paulo Freire': [
            ("Pedagogy of the Oppressed", '9780826412768'),
        ],
        'Diane S. Ravitch': [
            ("The Death and Life of the Great American School System", '9780465050464'),
        ],
        'M. Ambrose, M. Bridges, M. DiPietro, M. Lovett, M. Norman': [
            ("How Learning Works: Seven Research-Based Principles for Smart Teaching", '9780470484104'),
        ],
    }

    created = 0
    for author_name, books in mapping.items():
        author, _ = Auteur.objects.get_or_create(nom=author_name)
        for title, isbn in books:
            if not Livre.objects.filter(titre=title, auteur=author).exists():
                Livre.objects.create(titre=title, auteur=author, isbn=isbn, disponible=True)
                created += 1

    print(f'Seed éducatif: {created} livre(s) ajoutés.')


def run(force=False):
    if force:
        print('Mode force: suppression des données existantes...')
        Emprunt.objects.all().delete()
        Livre.objects.all().delete()
        Auteur.objects.all().delete()
    else:
        if Auteur.objects.exists() or Livre.objects.exists():
            print('La base contient déjà des données — exécution partielle du seed pour compléter.')

    seed_books()


if __name__ == '__main__':
    force_flag = ('force' in sys.argv) or ('--force' in sys.argv)
    run(force=force_flag)
