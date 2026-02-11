from django.db import models
from django.contrib.auth.models import User

class Produit(models.Model):
    vendeur = models.ForeignKey(User, on_delete=models.CASCADE, related_name='produits')
    titre = models.CharField(max_length=255)
    description = models.TextField(blank=True)
    video = models.FileField(upload_to='videos/', blank=True, null=True)
    external_video_url = models.URLField(blank=True, null=True, help_text="URL vidéo externe (ex: MP4 direct) si pas d'upload")
    prix_public = models.DecimalField(max_digits=10, decimal_places=2)
    prix_min = models.DecimalField(max_digits=10, decimal_places=2, help_text="Prix minimum accepté (caché)")
    vendeur_verifie = models.BooleanField(default=False)
    cree_le = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.titre

    @property
    def video_url(self):
        if self.video:
            return self.video.url
        if self.external_video_url:
            return self.external_video_url
        return ""

class Negociation(models.Model):
    STATUT_CHOICES = [
        ('EN_COURS', 'En cours'),
        ('ACCEPTE', 'Accepté'),
        ('REFUSE', 'Refusé'),
    ]

    produit = models.ForeignKey(Produit, on_delete=models.CASCADE, related_name='negociations')
    acheteur = models.ForeignKey(User, on_delete=models.CASCADE, related_name='negociations', null=True, blank=True)
    session_id = models.CharField(max_length=255, blank=True, null=True, help_text="Pour les acheteurs non connectés")
    offre = models.DecimalField(max_digits=10, decimal_places=2)
    statut = models.CharField(max_length=20, choices=STATUT_CHOICES, default='EN_COURS')
    date_creation = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.produit.titre} - {self.offre}"

class Commande(models.Model):
    produit = models.ForeignKey(Produit, on_delete=models.CASCADE)
    acheteur = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True)
    prix_final = models.DecimalField(max_digits=10, decimal_places=2)
    date_commande = models.DateTimeField(auto_now_add=True)
    paye = models.BooleanField(default=False)

    def __str__(self):
        return f"Commande {self.id} - {self.produit.titre}"
