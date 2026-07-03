"""
Commande Django pour encoder en masse les photos criminelles
"""
from django.core.management.base import BaseCommand
from biometrics.models import PhotoCriminelle
from biometrics.services import biometric_service


class Command(BaseCommand):
    help = 'Encode en masse les photos criminelles qui n\'ont pas encore d\'encodage'

    def add_arguments(self, parser):
        parser.add_argument(
            '--all',
            action='store_true',
            help='Réencoder toutes les photos, même celles déjà encodées',
        )
        parser.add_argument(
            '--limit',
            type=int,
            help='Limiter le nombre de photos à encoder',
        )
        parser.add_argument(
            '--type',
            type=str,
            help='Type de photo à encoder (FACE, PROFIL_GAUCHE, etc.)',
        )

    def handle(self, *args, **options):
        self.stdout.write(self.style.SUCCESS('=== Encodage en masse des photos ===\n'))

        # Filtrer les photos selon les options
        if options['all']:
            queryset = PhotoCriminelle.objects.exclude(image='')
            self.stdout.write('Mode: Réencodage de toutes les photos')
        else:
            queryset = PhotoCriminelle.objects.filter(
                encodage_facial__in=['', None]
            ).exclude(image='')
            self.stdout.write('Mode: Encodage des photos sans encodage uniquement')

        # Filtrer par type si spécifié
        if options['type']:
            queryset = queryset.filter(type_photo=options['type'])
            self.stdout.write(f'Filtre: Type de photo = {options["type"]}')

        # Limiter le nombre si spécifié
        if options['limit']:
            queryset = queryset[:options['limit']]
            self.stdout.write(f'Limite: {options["limit"]} photos maximum')

        total = queryset.count()
        self.stdout.write(f'\nNombre de photos à traiter: {total}\n')

        if total == 0:
            self.stdout.write(self.style.WARNING('Aucune photo à encoder.'))
            return

        # Lancer l'encodage
        self.stdout.write('Démarrage de l\'encodage...\n')
        
        stats = biometric_service.batch_encode_photos(queryset)

        # Afficher les résultats
        self.stdout.write(self.style.SUCCESS('\n=== Résultats ==='))
        self.stdout.write(f'Total traité: {stats["total"]}')
        self.stdout.write(self.style.SUCCESS(f'✓ Succès: {stats["success"]}'))
        self.stdout.write(self.style.ERROR(f'✗ Échecs: {stats["failed"]}'))
        self.stdout.write(self.style.WARNING(f'⚠ Sans visage: {stats["no_face"]}'))

        if stats['success'] > 0:
            self.stdout.write(self.style.SUCCESS(f'\n✓ {stats["success"]} photo(s) encodée(s) avec succès !'))

