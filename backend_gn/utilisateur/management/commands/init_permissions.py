"""
Commande Django pour initialiser les permissions et créer des utilisateurs de test
"""
from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model

from utilisateur.permissions import ROLES_PREDEFINIS
from utilisateur.security_helpers import get_dev_password

User = get_user_model()

TEST_USER_SPECS = [
    {
        'username': 'Ricardo',
        'email': 'admin@gendarmerie.dz',
        'role': 'Administrateur Système',
        'nom': 'Admin',
        'prenom': 'Système',
        'grade': 'Colonel',
        'matricule': 'ADM001',
        'is_superuser': True,
        'is_staff': True,
    },
    {
        'username': 'enqueteur_principal1',
        'email': 'enqueteur.principal1@gendarmerie.dz',
        'role': 'Enquêteur Principal',
        'nom': 'Benali',
        'prenom': 'Ahmed',
        'grade': 'Capitaine',
        'matricule': 'ENQ001',
    },
    {
        'username': 'enqueteur_principal2',
        'email': 'enqueteur.principal2@gendarmerie.dz',
        'role': 'Enquêteur Principal',
        'nom': 'Meziane',
        'prenom': 'Fatima',
        'grade': 'Lieutenant',
        'matricule': 'ENQ002',
    },
    {
        'username': 'enqueteur',
        'email': 'enqueteur@gendarmerie.dz',
        'role': 'Enquêteur',
        'nom': 'Khelifa',
        'prenom': 'Youssef',
        'grade': 'Lieutenant',
        'matricule': 'ENQ003',
    },
    {
        'username': 'analyste',
        'email': 'analyste@gendarmerie.dz',
        'role': 'Analyste',
        'nom': 'Bouazza',
        'prenom': 'Samira',
        'grade': 'Ingénieur',
        'matricule': 'ANA001',
    },
    {
        'username': 'observateur',
        'email': 'observateur@gendarmerie.dz',
        'role': 'Observateur',
        'nom': 'Taleb',
        'prenom': 'Leila',
        'grade': 'Capitaine',
        'matricule': 'OBS001',
    },
]


class Command(BaseCommand):
    help = 'Initialise les permissions et crée des utilisateurs de test pour chaque rôle'

    def handle(self, *args, **options):
        try:
            default_password = get_dev_password()
        except Exception as e:
            self.stderr.write(self.style.ERROR(str(e)))
            return

        self.stdout.write(self.style.SUCCESS(' Initialisation du système de permissions...'))

        self.stdout.write(self.style.WARNING('\n Rôles disponibles:'))
        for role_name, role_info in ROLES_PREDEFINIS.items():
            self.stdout.write(f'  - {role_name}: {len(role_info["permissions"])} permissions')

        self.stdout.write(self.style.WARNING('\n Création des utilisateurs de test...'))

        created_count = 0
        updated_count = 0

        for spec in TEST_USER_SPECS:
            user_data = dict(spec)
            username = user_data.pop('username')
            email = user_data.pop('email')

            user, created = User.objects.get_or_create(
                username=username,
                defaults={'email': email, **user_data},
            )

            if created:
                user.set_password(default_password)
                user.save()
                created_count += 1
                self.stdout.write(
                    self.style.SUCCESS(f'   Créé: {username} ({user_data["role"]})')
                )
            else:
                for key, value in user_data.items():
                    setattr(user, key, value)
                user.save()
                updated_count += 1
                self.stdout.write(
                    self.style.WARNING(f'  ℹ  Mis à jour: {username} ({user_data["role"]})')
                )

        self.stdout.write(self.style.SUCCESS(f'\n Terminé!'))
        self.stdout.write(f'  - Utilisateurs créés: {created_count}')
        self.stdout.write(f'  - Utilisateurs mis à jour: {updated_count}')

        self.stdout.write(self.style.WARNING('\n Identifiants de connexion:'))
        self.stdout.write(self.style.WARNING('─' * 70))
        for spec in TEST_USER_SPECS:
            self.stdout.write(
                f'  {spec["role"]:25} | {spec["username"]:20} | '
                f'Mot de passe: DEV_DEFAULT_PASSWORD (.env)'
            )
        self.stdout.write(self.style.WARNING('─' * 70))

        self.stdout.write(self.style.SUCCESS('\n Système de permissions initialisé avec succès!'))
