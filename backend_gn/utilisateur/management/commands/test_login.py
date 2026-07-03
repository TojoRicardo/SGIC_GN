"""
Commande Django pour tester l'authentification d'un utilisateur
"""
from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model

User = get_user_model()


class Command(BaseCommand):
    help = 'Teste l\'authentification d\'un utilisateur'

    def handle(self, *args, **options):
        self.stdout.write(self.style.WARNING('Test de connexion administrateur...'))
        self.stdout.write('=' * 70)
        
        try:
            # Récupérer l'utilisateur admin
            admin_user = User.objects.get(username='admin')
            
            # Afficher les informations de l'utilisateur
            self.stdout.write(self.style.SUCCESS('\nUtilisateur trouve:'))
            self.stdout.write(f'  - Username: {admin_user.username}')
            self.stdout.write(f'  - Email: {admin_user.email}')
            self.stdout.write(f'  - Nom complet: {admin_user.get_full_name()}')
            self.stdout.write(f'  - Role: {admin_user.role}')
            self.stdout.write(f'  - Grade: {admin_user.grade}')
            self.stdout.write(f'  - Is active: {admin_user.is_active}')
            self.stdout.write(f'  - Is superuser: {admin_user.is_superuser}')
            self.stdout.write(f'  - Is staff: {admin_user.is_staff}')
            
            # Tester le mot de passe
            test_password = 'Ricardo123'
            self.stdout.write(f'\nTest du mot de passe: {test_password}')
            
            if admin_user.check_password(test_password):
                self.stdout.write(self.style.SUCCESS('MOT DE PASSE CORRECT !'))
                self.stdout.write('')
                self.stdout.write(self.style.SUCCESS('=' * 70))
                self.stdout.write(self.style.SUCCESS('CREDENTIALS DE CONNEXION:'))
                self.stdout.write(self.style.SUCCESS('=' * 70))
                self.stdout.write(self.style.WARNING(f'  Email: {admin_user.email}'))
                self.stdout.write(self.style.WARNING(f'  Mot de passe: {test_password}'))
                self.stdout.write(self.style.SUCCESS('=' * 70))
                self.stdout.write('')
                self.stdout.write(self.style.WARNING('IMPORTANT: Utilisez l\'EMAIL pour vous connecter, pas le username!'))
            else:
                self.stdout.write(self.style.ERROR('MOT DE PASSE INCORRECT !'))
                self.stdout.write(self.style.WARNING('Le mot de passe stocke ne correspond pas.'))
            
        except User.DoesNotExist:
            self.stdout.write(self.style.ERROR('ERREUR: L\'utilisateur admin n\'existe pas.'))
            self.stdout.write(self.style.WARNING('Executez: python manage.py change_admin_password'))
        except Exception as e:
            self.stdout.write(self.style.ERROR(f'ERREUR: {str(e)}'))

