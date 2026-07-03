"""
Commande Django pour créer un super utilisateur unique nommé "superadmin"
Usage: python manage.py create_superadmin
"""

from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model
from django.db import IntegrityError


class Command(BaseCommand):
    help = 'Crée un super utilisateur unique nommé "superadmin" avec des droits complets'
    
    def add_arguments(self, parser):
        parser.add_argument(
            '--username',
            type=str,
            default='superadmin',
            help='Nom d\'utilisateur du super admin (défaut: superadmin)'
        )
        parser.add_argument(
            '--email',
            type=str,
            default='superadmin@gendarmerie.gov',
            help='Email du super admin (défaut: superadmin@gendarmerie.gov)'
        )
        parser.add_argument(
            '--password',
            type=str,
            help='Mot de passe du super admin (si non fourni, sera demandé)'
        )
        parser.add_argument(
            '--noinput',
            action='store_true',
            help='Ne pas demander d\'interaction utilisateur'
        )
    
    def handle(self, *args, **options):
        User = get_user_model()
        username = options['username']
        email = options['email']
        password = options.get('password')
        noinput = options.get('noinput', False)
        
        # Vérifier si le super admin existe déjà
        try:
            existing_user = User.objects.get(username=username)
            if existing_user.is_superuser:
                self.stdout.write(
                    self.style.WARNING(f'Le super utilisateur "{username}" existe déjà.')
                )
                if not noinput:
                    response = input('Voulez-vous le réinitialiser ? (o/N): ')
                    if response.lower() != 'o':
                        self.stdout.write(self.style.SUCCESS('Opération annulée.'))
                        return
                
                # Réinitialiser le super admin existant
                if not password:
                    if noinput:
                        self.stdout.write(
                            self.style.ERROR('Le mot de passe est requis avec --noinput.')
                        )
                        return
                    password = self._get_password()
                
                existing_user.set_password(password)
                existing_user.email = email
                existing_user.is_superuser = True
                existing_user.is_staff = True
                existing_user.is_active = True
                existing_user.save()
                
                self.stdout.write(
                    self.style.SUCCESS(
                        f'Super utilisateur "{username}" réinitialisé avec succès.'
                    )
                )
                return
            else:
                # L'utilisateur existe mais n'est pas super admin
                self.stdout.write(
                    self.style.WARNING(
                        f'L\'utilisateur "{username}" existe mais n\'est pas super admin.'
                    )
                )
                if not noinput:
                    response = input('Voulez-vous le promouvoir super admin ? (o/N): ')
                    if response.lower() != 'o':
                        self.stdout.write(self.style.SUCCESS('Opération annulée.'))
                        return
                
                if not password:
                    if noinput:
                        self.stdout.write(
                            self.style.ERROR('Le mot de passe est requis avec --noinput.')
                        )
                        return
                    password = self._get_password()
                
                existing_user.set_password(password)
                existing_user.email = email
                existing_user.is_superuser = True
                existing_user.is_staff = True
                existing_user.is_active = True
                existing_user.save()
                
                self.stdout.write(
                    self.style.SUCCESS(
                        f'Utilisateur "{username}" promu super admin avec succès.'
                    )
                )
                return
        
        except User.DoesNotExist:
            # Créer le super admin
            if not password:
                if noinput:
                    self.stdout.write(
                        self.style.ERROR('Le mot de passe est requis avec --noinput.')
                    )
                    return
                password = self._get_password()
            
            try:
                User.objects.create_superuser(
                    username=username,
                    email=email,
                    password=password
                )
                self.stdout.write(
                    self.style.SUCCESS(
                        f'Super utilisateur "{username}" créé avec succès.'
                    )
                )
            except IntegrityError:
                self.stdout.write(
                    self.style.ERROR(
                        f'Erreur lors de la création du super utilisateur "{username}".'
                    )
                )
    
    def _get_password(self):
        """Demande le mot de passe à l'utilisateur"""
        from getpass import getpass
        
        password = getpass('Mot de passe: ')
        password_confirm = getpass('Confirmer le mot de passe: ')
        
        if password != password_confirm:
            self.stdout.write(self.style.ERROR('Les mots de passe ne correspondent pas.'))
            return self._get_password()
        
        if len(password) < 8:
            self.stdout.write(
                self.style.WARNING('Le mot de passe doit contenir au moins 8 caractères.')
            )
            response = input('Continuer quand même ? (o/N): ')
            if response.lower() != 'o':
                return self._get_password()
        
        return password

