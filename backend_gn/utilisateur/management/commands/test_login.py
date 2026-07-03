"""
Commande Django pour tester l'authentification d'un utilisateur
"""
import os

from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model

from utilisateur.security_helpers import get_optional_password

User = get_user_model()


class Command(BaseCommand):
    help = 'Teste l\'authentification d\'un utilisateur'

    def add_arguments(self, parser):
        parser.add_argument(
            '--username',
            type=str,
            default=os.environ.get('ADMIN_USERNAME', 'admin'),
        )
        parser.add_argument(
            '--password',
            type=str,
            help='Mot de passe a tester (ou DEV_DEFAULT_PASSWORD / ADMIN_PASSWORD)',
        )

    def handle(self, *args, **options):
        test_password = get_optional_password(
            'DEV_DEFAULT_PASSWORD',
            options.get('password') or os.environ.get('ADMIN_PASSWORD'),
        )
        if not test_password:
            self.stderr.write(
                self.style.ERROR(
                    'Mot de passe requis : --password, DEV_DEFAULT_PASSWORD ou ADMIN_PASSWORD.'
                )
            )
            return

        username = options['username']
        self.stdout.write(self.style.WARNING('Test de connexion administrateur...'))
        self.stdout.write('=' * 70)

        try:
            admin_user = User.objects.get(username=username)

            self.stdout.write(self.style.SUCCESS('\nUtilisateur trouve:'))
            self.stdout.write(f'  - Username: {admin_user.username}')
            self.stdout.write(f'  - Email: {admin_user.email}')
            self.stdout.write(f'  - Nom complet: {admin_user.get_full_name()}')
            self.stdout.write(f'  - Role: {admin_user.role}')
            self.stdout.write(f'  - Grade: {admin_user.grade}')
            self.stdout.write(f'  - Is active: {admin_user.is_active}')
            self.stdout.write(f'  - Is superuser: {admin_user.is_superuser}')
            self.stdout.write(f'  - Is staff: {admin_user.is_staff}')

            if admin_user.check_password(test_password):
                self.stdout.write(self.style.SUCCESS('MOT DE PASSE CORRECT !'))
                self.stdout.write(self.style.WARNING('Utilisez l\'EMAIL pour vous connecter, pas le username.'))
            else:
                self.stdout.write(self.style.ERROR('MOT DE PASSE INCORRECT !'))
                self.stdout.write(self.style.WARNING('Le mot de passe teste ne correspond pas.'))

        except User.DoesNotExist:
            self.stdout.write(self.style.ERROR(f'ERREUR: L\'utilisateur {username} n\'existe pas.'))
            self.stdout.write(self.style.WARNING('Executez: python manage.py change_admin_password'))
        except Exception as e:
            self.stdout.write(self.style.ERROR(f'ERREUR: {str(e)}'))
