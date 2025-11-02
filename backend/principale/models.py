from django.db import models

# Create your models here.
# models.py

class Produit(models.Model):
    CATEGORIE_CHOICES = [
        ('H', 'Homme'),
        ('F', 'Femme'),
        ('HF', 'Les deux'),
    ]

    nom = models.CharField(max_length=100)
    description = models.TextField()
    prix = models.DecimalField(max_digits=10, decimal_places=2)
    categorie = models.CharField(max_length=2, choices=CATEGORIE_CHOICES)
    image = models.ImageField(upload_to='produits/', null=True, blank=True)

    def __str__(self):
        return self.nom

from django.db import models

class Utilisateur(models.Model):
    nom_complet = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    mot_de_passe = models.CharField(max_length=100)
    telephone = models.CharField(max_length=20)
    adresse = models.TextField()
    is_admin = models.BooleanField(default=False)  
    
    def __str__(self):
        return self.nom_complet



