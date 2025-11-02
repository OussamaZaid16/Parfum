from principale.models import Utilisateur

def utilisateur_connecte(request):
    user_id = request.session.get('user_id')

    try:
        user_id = int(user_id)
    except (TypeError, ValueError):
        return {'utilisateur': None, 'is_admin': False}

    utilisateur = Utilisateur.objects.filter(id=user_id).first()
    is_admin = request.session.get('is_admin', False)  # ✅ clé ici

    return {
        'utilisateur': utilisateur,
        'is_admin': is_admin
    }

from .models import Utilisateur

def utilisateur_context(request):
    user_id = request.session.get('user_id')
    is_admin = request.session.get('is_admin', False)
    utilisateur = None

    if user_id:
        try:
            utilisateur = Utilisateur.objects.get(id=user_id)
        except Utilisateur.DoesNotExist:
            pass

    if utilisateur and not is_admin:
        is_admin = getattr(utilisateur, 'is_admin', False)

    return {
        'utilisateur': utilisateur,
        'is_admin': is_admin,
    }
