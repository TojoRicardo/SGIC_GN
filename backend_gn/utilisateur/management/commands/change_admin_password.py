"""
Commande Django pour changer le mot de passe de l'administrateur
"""
import os

from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model

from utilisateur.security_helpers import get_optional_password

User = get_user_model()


class Command(BaseCommand):
    help = 'Change le mot de passe de l\'administrateur'

    def add_arguments(self, parser):
        parser.add_argument(
            '--password',
            type=str,
            help='Nouveau mot de passe (ou variable ADMIN_PASSWORD)',
        )
        parser.add_argument(
            '--username',
            type=str,
            default=os.environ.get('ADMIN_USERNAME', 'Ricardo'),
            help='Nom d\'utilisateur administrateur',
        )

    def handle(self, *args, **options):
        new_password = get_optional_password('ADMIN_PASSWORD', options.get('password'))
        if not new_password:
            self.stderr.write(
                self.style.ERROR(
                    'Mot de passe requis : utilisez --password ou la variable ADMIN_PASSWORD.'
                )
            )
            return

        username = options['username']
        self.stdout.write(self.style.WARNING('Modification/Creation du mot de passe administrateur...'))

        try:
            admin_user, created = User.objects.get_or_create(
                username=username,
                defaults={
                    'email': os.environ.get('ADMIN_EMAIL', 'admin@gendarmerie.dz'),
                    'role': 'Administrateur Système',
                    'nom': 'Admin',
                    'prenom': 'Système',
                    'grade': 'Colonel',
                    'matricule': 'ADM001',
                    'is_superuser': True,
                    'is_staff': True,
                    'statut': 'actif',
                },
            )

            admin_user.set_password(new_password)
            admin_user.save()

            if created:
                self.stdout.write(self.style.SUCCESS('Utilisateur administrateur cree avec succes!'))
            else:
                self.stdout.write(self.style.SUCCESS('Mot de passe administrateur modifie avec succes!'))

            self.stdout.write(self.style.SUCCESS(f'   Username: {username}'))
            self.stdout.write(self.style.SUCCESS(f'   Email: {admin_user.email}'))
            self.stdout.write(
                self.style.WARNING(
                    '\nImportant: le mot de passe n\'est pas affiché pour des raisons de securite.'
                )
            )

        except Exception as e:
            self.stdout.write(self.style.ERROR(f'Erreur lors de la modification: {str(e)}'))
