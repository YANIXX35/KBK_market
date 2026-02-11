import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'elite_market.settings')
django.setup()

from django.contrib.auth.models import User
from core.models import Produit

def create_mock_data():
    # Créer un superuser admin si n'existe pas
    if not User.objects.filter(username='admin').exists():
        User.objects.create_superuser('admin', 'admin@example.com', 'admin')
        print("Superuser 'admin' créé.")

    # Créer un vendeur
    vendeur, created = User.objects.get_or_create(username='vendeur_pro')
    if created:
        vendeur.set_password('vendeur123')
        vendeur.save()
        print("Vendeur 'vendeur_pro' créé.")

    # Supprimer les produits existants pour éviter les doublons lors de re-runs
    Produit.objects.all().delete()

    # Liens vidéos de test (Google Storage Sample Videos)
    video_1 = 'http://commondatastorage.googleapis.com/gtv-videos-bucket/sample/ForBiggerJoyrides.mp4'
    video_2 = 'http://commondatastorage.googleapis.com/gtv-videos-bucket/sample/ForBiggerBlazes.mp4'
    video_3 = 'http://commondatastorage.googleapis.com/gtv-videos-bucket/sample/ForBiggerEscapes.mp4'
    video_4 = 'http://commondatastorage.googleapis.com/gtv-videos-bucket/sample/ForBiggerFun.mp4'

    produits_data = [
        {
            'titre': 'Montre Rolex Submariner (Replica)',
            'description': 'Montre de luxe haute qualité, mouvement automatique, étanche. Finition or et acier.',
            'prix_public': 150.00,
            'prix_min': 120.00,
            'external_video_url': video_1,
            'vendeur_verifie': True
        },
        {
            'titre': 'Sac à main Cuir Véritable',
            'description': 'Sac élégant pour toutes les occasions. Cuir véritable importé.',
            'prix_public': 80.00,
            'prix_min': 60.00,
            'external_video_url': video_2,
            'vendeur_verifie': False
        },
        {
            'titre': 'Sneakers Limited Edition',
            'description': 'Baskets rares, très confortables. Design unique.',
            'prix_public': 200.00,
            'prix_min': 180.00,
            'external_video_url': video_3,
            'vendeur_verifie': True
        },
        {
            'titre': 'Lunettes de Soleil Vintage',
            'description': 'Style rétro, protection UV400. Cadre doré.',
            'prix_public': 45.00,
            'prix_min': 35.00,
            'external_video_url': video_4,
            'vendeur_verifie': True
        }
    ]

    for data in produits_data:
        Produit.objects.create(
            vendeur=vendeur,
            titre=data['titre'],
            description=data['description'],
            prix_public=data['prix_public'],
            prix_min=data['prix_min'],
            external_video_url=data['external_video_url'],
            vendeur_verifie=data['vendeur_verifie']
        )
        print(f"Produit '{data['titre']}' créé.")

if __name__ == '__main__':
    create_mock_data()
