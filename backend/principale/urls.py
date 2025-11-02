from django.urls import path
from .views import PrincipaleView
from .views import afficher_produits
from . import views
from .views import signup, login_view
from .views import home, login_view
urlpatterns=[
    path('principale',PrincipaleView.as_view(),name='principale'),
    path('produits', afficher_produits, name='liste_produits'),
    path('a-propos/', views.propos, name='propos'),
    path('produit/<int:id>/', views.produit_detail, name='produit_detail'),
    path('categorie/', views.selection_categorie, name='selection_categorie'),
    path('produits/categorie/<str:categorie_code>/', views.produits_par_categorie, name='produits_par_categorie'),
    path('mentions-legales/', views.mentions_legales, name='mentions_legales'),
    path('politique-confidentialite/', views.politique_confidentialite, name='politique_confidentialite'),
    path('conditions-generales-de-vente/', views.conditions_generales_vente, name='conditions_generales_vente'),
    path('signup/', signup, name='signup'),
    path('login/', login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('bienvenue/', views.bienvenue, name='bienvenue'),
    path('profile/', views.profile_view, name='profile'),
    path('', home, name='home'), 
   
    path('profil/', views.profil_view, name='profil'),
    path('modifier-telephone/', views.modifier_telephone, name='modifier_telephone'),
    path('modifier-adresse/', views.modifier_adresse, name='modifier_adresse'),
    path('admin-produits/', views.admin_produits, name='admin_produits'),
    path('gestion/produits/ajouter/', views.ajouter_produit, name='ajouter_produit'),
    path('utilisateurs/', views.liste_utilisateurs, name='liste_utilisateurs'),
    path('utilisateurs/supprimer/<int:id>/', views.supprimer_utilisateur, name='supprimer_utilisateur'),
   
   
  

]