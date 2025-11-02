from django.contrib import admin
from .models import Produit
# Register your models here.

@admin.register(Produit)
class ProduitAdmin(admin.ModelAdmin):
    list_display = ('nom', 'categorie', 'prix', 'image_preview')
    list_filter = ('categorie',)
    search_fields = ('nom', 'description')

    def image_preview(self, obj):
        if obj.image:
            return f'<img src="{obj.image.url}" width="50" height="50" />'
        return "Pas d’image"
    image_preview.allow_tags = True
    image_preview.short_description = 'Aperçu'


from django.contrib import admin
from .models import Utilisateur

@admin.register(Utilisateur)
class UtilisateurAdmin(admin.ModelAdmin):
    list_display = ('nom_complet', 'email', 'telephone', 'adresse')
    search_fields = ('nom_complet', 'email')




