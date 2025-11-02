from django.shortcuts import render
from .models import Produit

# Create your views here.
from django.views.generic import TemplateView
from .models import Produit

class PrincipaleView(TemplateView):
    template_name = 'principale/principale.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['derniers_produits'] = Produit.objects.filter(image__isnull=False).order_by('-id')[:7]
        return context


#de la template produits.html
def afficher_produits(request):
    produits = Produit.objects.all().order_by('-id')  # trie par id décroissant
    return render(request, 'principale/produits.html', {'produits': produits})



def propos(request):
     return render(request,'principale\propos.html')


from django.shortcuts import render, get_object_or_404
from .models import Produit

def produit_detail(request, id):
    produit = get_object_or_404(Produit, id=id)
    return render(request, 'principale/produit_detail.html', {'produit': produit})





from django.shortcuts import render
from .models import Produit

def selection_categorie(request):
    return render(request, 'principale/categorie_selection.html')

def produits_par_categorie(request, categorie_code):
    produits = Produit.objects.filter(categorie=categorie_code).order_by('-id')
    return render(request, 'principale/produits.html', {'produits': produits})

from django.shortcuts import render

def mentions_legales(request):
    return render(request, 'principale/mentions_legales.html')

def politique_confidentialite(request):
    return render(request, 'principale/politique_confidentialite.html')

def conditions_generales_vente(request):
    return render(request, 'principale/conditions_generales_vente.html')


from django.shortcuts import render, redirect
from .models import Utilisateur

def signup(request):
    if request.method == 'POST':
        nom_complet = request.POST['nom_complet']
        email = request.POST['email']
        mot_de_passe = request.POST['mot_de_passe']
        telephone = request.POST['telephone']
        adresse = request.POST['adresse']

        Utilisateur.objects.create(
            nom_complet=nom_complet,
            email=email,
            mot_de_passe=mot_de_passe,
            telephone=telephone,
            adresse=adresse
        )
        return redirect('login')
    return render(request, 'principale/signup.html')

from django.shortcuts import render, redirect
from principale.models import Utilisateur, Produit  # Import Produit pour récupérer la liste

from django.shortcuts import render, redirect
from .models import Utilisateur, Produit

def login_view(request):
    if request.method == 'POST':
        email = request.POST.get('email')
        mot_de_passe = request.POST.get('mot_de_passe')
        

        if email == 'admin@gmail.com' and mot_de_passe == 'admin':
         request.session['user_id'] = 1
         request.session['is_admin'] = True
         return redirect('home')

        else:
            try:
                utilisateur = Utilisateur.objects.get(email=email, mot_de_passe=mot_de_passe)
                request.session['user_id'] = utilisateur.id
                request.session['is_admin'] = False
                return redirect('home')
            except Utilisateur.DoesNotExist:
                return render(request, 'principale/login.html', {'error': 'Identifiants invalides'})

    return render(request, 'principale/login.html')

def home(request):
    user_id = request.session.get('user_id')
    is_admin_session = request.session.get('is_admin', False)  # ce que tu as stocké en session

    if not user_id:
        # Pas connecté, rediriger vers login
        return redirect('login')

    try:
        utilisateur = Utilisateur.objects.get(id=user_id)
    except Utilisateur.DoesNotExist:
        return redirect('login')

    # Priorité à la session, sinon à l’attribut utilisateur.is_admin
    is_admin = is_admin_session or getattr(utilisateur, 'is_admin', False)

    produits = Produit.objects.all().order_by('-id')

    context = {
        'utilisateur': utilisateur,
        'produits': produits,
        'is_admin': is_admin,
    }

    return render(request, 'base/base.html', context)



from django.shortcuts import redirect

def logout_view(request):
    # Supprime l'id utilisateur de la session pour "déconnecter"
    if 'user_id' in request.session:
        del request.session['user_id']
    return redirect('login')  # ou vers une autre page après déconnexion













from principale.models import Utilisateur

def some_view(request):
    utilisateur = None
    user_id = request.session.get('user_id')
    if user_id:
        utilisateur = Utilisateur.objects.filter(id=user_id).first()
    context = {
        'utilisateur': utilisateur,
        # autres données...
    }
    return render(request, 'template.html', context)

from principale.models import Utilisateur

def utilisateur_connecte(request):
    user_id = request.session.get('user_id')

    # Si user_id n'est pas un entier valide, on évite la requête
    try:
        user_id = int(user_id)
    except (TypeError, ValueError):
        # Par exemple, user_id vaut 'admin' ou None => on ignore
        return {'utilisateur': None}

    utilisateur = Utilisateur.objects.filter(id=user_id).first()
    return {'utilisateur': utilisateur}


def profile_view(request):
    # ta logique pour la page profil
    return render(request, 'profile.html')



def bienvenue(request):
    return render(request, 'principale/bienvenue.html')



from django.shortcuts import render, redirect
from .models import Utilisateur

def profil_view(request):
    user_id = request.session.get('user_id')
    if not user_id:
        return redirect('login')  # Redirige si pas connecté

    try:
        utilisateur = Utilisateur.objects.get(id=user_id)
    except Utilisateur.DoesNotExist:
        return redirect('login')

    return render(request, 'principale/profil.html', {
        'utilisateur': utilisateur
    })

from django.shortcuts import render, redirect
from .models import Utilisateur

def modifier_telephone(request):
    user_id = request.session.get('user_id')
    if not user_id:
        return redirect('login')

    utilisateur = Utilisateur.objects.get(id=user_id)

    if request.method == "POST":
        nouveau_tel = request.POST.get('telephone')
        utilisateur.telephone = nouveau_tel
        utilisateur.save()
        return redirect('profil')

    return render(request, 'principale/modifier_telephone.html', {'utilisateur': utilisateur})


def modifier_adresse(request):
    user_id = request.session.get('user_id')
    if not user_id:
        return redirect('login')

    utilisateur = Utilisateur.objects.get(id=user_id)

    if request.method == "POST":
        nouvelle_adresse = request.POST.get('adresse')
        utilisateur.adresse = nouvelle_adresse
        utilisateur.save()
        return redirect('profil')

    return render(request, 'principale/modifier_adresse.html', {'utilisateur': utilisateur})

from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Produit

@login_required
def admin_produits(request):
    if not request.user.is_staff and not request.user.is_superuser:
        return redirect('page_non_autorisee')

    error = None
    produits = Produit.objects.all()

    # Pour gérer ajout/modification/suppression dans une seule vue
    action = request.GET.get('action')  # 'ajouter', 'modifier', 'supprimer'
    produit_id = request.GET.get('id')

    produit = None
    if produit_id:
        produit = get_object_or_404(Produit, id=produit_id)

    if request.method == 'POST':
        # Traitement ajout/modif
        if 'ajouter' in request.POST or 'modifier' in request.POST:
            nom = request.POST.get('nom', '').strip()
            description = request.POST.get('description', '').strip()
            prix = request.POST.get('prix', '').strip()
            categorie = request.POST.get('categorie', '').strip()
            image = request.FILES.get('image')

            if not nom or not prix or not categorie:
                error = "Les champs Nom, Prix et Catégorie sont obligatoires."
            else:
                try:
                    prix_val = float(prix)
                    if 'ajouter' in request.POST:
                        p = Produit(nom=nom, description=description, prix=prix_val, categorie=categorie)
                        if image:
                            p.image = image
                        p.save()
                    elif 'modifier' in request.POST and produit:
                        produit.nom = nom
                        produit.description = description
                        produit.prix = prix_val
                        produit.categorie = categorie
                        if image:
                            produit.image = image
                        produit.save()
                    return redirect('admin_produits')
                except ValueError:
                    error = "Le prix doit être un nombre valide."

        # Traitement suppression
        elif 'supprimer' in request.POST and produit:
            produit.delete()
            return redirect('admin_produits')

    context = {
        'produits': produits,
        'error': error,
        'action': action,
        'produit': produit,
        'categories': Produit.CATEGORIE_CHOICES,
    }
    return render(request, 'principale/admin_produits.html', context)


@login_required
def ajouter_produit(request):
    categories = Produit.CATEGORIE_CHOICES
    if request.method == 'POST':
        nom = request.POST.get('nom')
        description = request.POST.get('description')
        prix = request.POST.get('prix')
        categorie = request.POST.get('categorie')
        image = request.FILES.get('image')

        if not nom or not prix or not categorie:
            return render(request, 'principale/ajouter_produit.html', {
                'error': 'Merci de remplir tous les champs obligatoires.',
                'categories': categories,
                'produit': request.POST,
            })

        produit = Produit(
            nom=nom,
            description=description,
            prix=prix,
            categorie=categorie,
            image=image,
        )
        produit.save()
        return redirect('admin_produits')

    return render(request, 'principale/ajouter_produit.html', {
        'categories': categories,
    })


# views.py
from django.shortcuts import render, redirect, get_object_or_404
from .models import Utilisateur

def liste_utilisateurs(request):
    utilisateurs = Utilisateur.objects.all()
    return render(request, 'principale/liste.html', {'utilisateurs': utilisateurs})

def supprimer_utilisateur(request, id):
    utilisateur = get_object_or_404(Utilisateur, id=id)
    utilisateur.delete()
    return redirect('liste_utilisateurs')


