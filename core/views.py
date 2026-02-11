from django.shortcuts import render
from django.views.generic import ListView, TemplateView, DetailView
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import Produit, Negociation

class IndexView(ListView):
    model = Produit
    template_name = 'index.html'
    context_object_name = 'produits'
    ordering = ['-cree_le']

class CartView(TemplateView):
    template_name = 'cart.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        # Pour l'instant, on récupère toutes les négociations si utilisateur connecté, 
        # sinon vide (ou implémenter session_id plus tard)
        if self.request.user.is_authenticated:
            context['negociations'] = Negociation.objects.filter(acheteur=self.request.user).order_by('-date_creation')
        else:
            context['negociations'] = [] # Ou gérer par session
        return context

class CheckoutView(TemplateView):
    template_name = 'checkout.html'

class ContactView(TemplateView):
    template_name = 'contact.html'

class ProductDetailView(DetailView):
    model = Produit
    template_name = 'product.html'
    context_object_name = 'produit'

class CategoryView(ListView):
    model = Produit
    template_name = 'categorie.html'
    context_object_name = 'produits'
    ordering = ['-cree_le']

class NegociationAPIView(APIView):
    def post(self, request):
        produit_id = request.data.get('produit_id')
        offre_montant = request.data.get('offre')
        
        try:
            produit = Produit.objects.get(id=produit_id)
            offre_montant = float(offre_montant)
        except (Produit.DoesNotExist, ValueError):
            return Response({'error': 'Données invalides'}, status=status.HTTP_400_BAD_REQUEST)

        # Logique de négociation automatique
        statut = 'REFUSE'
        if offre_montant >= float(produit.prix_min):
            statut = 'ACCEPTE'
        
        # Créer la négociation
        negociation = Negociation.objects.create(
            produit=produit,
            acheteur=request.user if request.user.is_authenticated else None,
            offre=offre_montant,
            statut=statut
        )

        return Response({
            'statut': statut,
            'message': 'Offre acceptée !' if statut == 'ACCEPTE' else 'Offre trop basse, essayez encore.'
        })
