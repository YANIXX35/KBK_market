from django.contrib import admin
from .models import Produit, Negociation, Commande

@admin.register(Produit)
class ProduitAdmin(admin.ModelAdmin):
    list_display = ('titre', 'prix_public', 'vendeur', 'vendeur_verifie', 'cree_le')
    list_filter = ('vendeur_verifie', 'cree_le')
    search_fields = ('titre', 'description')

@admin.register(Negociation)
class NegociationAdmin(admin.ModelAdmin):
    list_display = ('produit', 'acheteur', 'offre', 'statut', 'date_creation')
    list_filter = ('statut',)

@admin.register(Commande)
class CommandeAdmin(admin.ModelAdmin):
    list_display = ('produit', 'acheteur', 'prix_final', 'paye', 'date_commande')
    list_filter = ('paye',)
