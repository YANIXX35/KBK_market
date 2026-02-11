from django.urls import path
from .views import IndexView, NegociationAPIView, CartView, CheckoutView, ContactView, ProductDetailView, CategoryView

urlpatterns = [
    path('', IndexView.as_view(), name='index'),
    path('panier/', CartView.as_view(), name='cart'),
    path('caisse/', CheckoutView.as_view(), name='checkout'),
    path('contact/', ContactView.as_view(), name='contact'),
    path('produit/<int:pk>/', ProductDetailView.as_view(), name='product_detail'),
    path('categorie/', CategoryView.as_view(), name='category'),
    path('api/negocier/', NegociationAPIView.as_view(), name='api_negocier'),
]
