"""
Commande Django pour tester la reconnaissance faciale
"""
import os
from django.core.management.base import BaseCommand
from django.core.files import File
from biometrics.models import ReconnaissanceFaciale
from biometrics.services import biometric_service


class Command(BaseCommand):
    help = 'Teste la reconnaissance faciale avec une image'

    def add_arguments(self, parser):
        parser.add_argument(
            'image_path',
            type=str,
            help='Chemin vers l\'image à rechercher',
        )
        parser.add_argument(
            '--confidence',
            type=float,
            default=0.6,
            help='Seuil de confiance minimum (0-1)',
        )
        parser.add_argument(
            '--max-results',
            type=int,
            default=10,
            help='Nombre maximum de résultats',
        )
        parser.add_argument(
            '--enquete-id',
            type=int,
            help='ID de l\'enquête associée',
        )

    def handle(self, *args, **options):
        image_path = options['image_path']
        confidence = options['confidence']
        max_results = options['max_results']
        enquete_id = options.get('enquete_id')

        self.stdout.write(self.style.SUCCESS('=== Test de reconnaissance faciale ===\n'))
        self.stdout.write(f'Image: {image_path}')
        self.stdout.write(f'Seuil de confiance: {confidence}')
        self.stdout.write(f'Résultats max: {max_results}\n')

        # Vérifier que l'image existe
        if not os.path.exists(image_path):
            self.stdout.write(self.style.ERROR(f'✗ Erreur: Le fichier {image_path} n\'existe pas.'))
            return

        # Créer une reconnaissance faciale
        try:
            with open(image_path, 'rb') as img_file:
                reconnaissance = ReconnaissanceFaciale.objects.create(
                    photo_recherchee=File(img_file, name=os.path.basename(image_path)),
                    enquete_id=enquete_id,
                    notes=f'Test de reconnaissance via commande Django'
                )

            self.stdout.write(self.style.SUCCESS(f'✓ Reconnaissance créée (ID: {reconnaissance.id})'))
            self.stdout.write('Recherche en cours...\n')

            # Lancer la reconnaissance
            correspondances = biometric_service.perform_facial_recognition(
                reconnaissance,
                confidence_threshold=confidence,
                max_results=max_results
            )

            # Afficher les résultats
            self.stdout.write(self.style.SUCCESS(f'\n=== Résultats: {len(correspondances)} correspondance(s) ===\n'))

            if correspondances:
                for i, corr in enumerate(correspondances, 1):
                    self.stdout.write(f'{i}. {corr.criminel}')
                    self.stdout.write(f'   Score: {corr.score_confiance:.2%}')
                    self.stdout.write(f'   Distance: {corr.distance_euclidienne:.4f}')
                    if corr.photo_correspondante:
                        self.stdout.write(f'   Photo: {corr.photo_correspondante.image.name}')
                    self.stdout.write('')
            else:
                self.stdout.write(self.style.WARNING('Aucune correspondance trouvée.'))

        except Exception as e:
            self.stdout.write(self.style.ERROR(f'✗ Erreur: {str(e)}'))

