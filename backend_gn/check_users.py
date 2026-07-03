import os, sys, traceback
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'backend_gn.settings')

try:
    import django
    django.setup()
    from django.contrib.auth import get_user_model
    User = get_user_model()

    count = User.objects.count()
    print(f"Nombre total d'utilisateurs: {count}")
    
    if count == 0:
        print("AUCUN UTILISATEUR DANS LA BASE DE DONNEES!")
        print("Il faut creer un superuser: python manage.py createsuperuser")
    else:
        users = User.objects.all()[:10]
        for u in users:
            has_pw = bool(u.password and not u.password.startswith('!'))
            statut = getattr(u, 'statut', 'N/A')
            print(f"  id={u.id} | username={u.username} | email={u.email} | active={u.is_active} | statut={statut} | has_password={has_pw}")
        
        print("\nTest d'authentification avec le premier utilisateur actif:")
        active_user = User.objects.filter(is_active=True).first()
        if active_user:
            print(f"  Utilisateur actif: {active_user.username} ({active_user.email})")
            print(f"  Has usable password: {active_user.has_usable_password()}")
        else:
            print("  AUCUN UTILISATEUR ACTIF!")
except Exception as e:
    print(f"ERREUR: {e}")
    traceback.print_exc()
