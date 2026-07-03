"""
Commande Django pour purger les données expirées
Conforme à la politique de rétention INTERPOL/RGPD

Usage:
    python manage.py purge_expired_data
    python manage.py purge_expired_data --dry-run
    python manage.py purge_expired_data --force
"""

from django.core.management.base import BaseCommand
from django.utils import timezone
from django.db import transaction
from interpol_ifrs.models import Person, AuditLog


class Command(BaseCommand):
    help = 'Purge les données biométriques expirées selon la politique de rétention'
    
    def add_arguments(self, parser):
        parser.add_argument(
            '--dry-run',
            action='store_true',
            help='Afficher ce qui serait purgé sans vraiment purger',
        )
        parser.add_argument(
            '--force',
            action='store_true',
            help='Purger sans demander confirmation',
        )
    
    def handle(self, *args, **options):
        dry_run = options['dry_run']
        force = options['force']
        
        self.stdout.write(self.style.NOTICE('🗑️  Démarrage du processus de purge INTERPOL IFRS'))
        
        # Trouver les Person à purger
        persons_to_purge = []
        for person in Person.objects.all():
            if person.should_be_purged():
                persons_to_purge.append(person)
        
        if not persons_to_purge:
            self.stdout.write(self.style.SUCCESS('✅ Aucune donnée à purger'))
            return
        
        self.stdout.write(f'\n📋 {len(persons_to_purge)} profil(s) à purger:')
        for person in persons_to_purge:
            images_count = person.biometric_images.count()
            encodings_count = person.face_encodings.count()
            self.stdout.write(
                f'  - {person.matricule} ({person.full_name}) '
                f'[{images_count} images, {encodings_count} encodings] '
                f'- Rétention: {person.data_retention_date}'
            )
        
        if dry_run:
            self.stdout.write(self.style.WARNING('\n⚠️  MODE DRY-RUN - Aucune donnée ne sera supprimée'))
            return
        
        # Demander confirmation si pas --force
        if not force:
            confirm = input(f'\n⚠️  Confirmer la suppression de {len(persons_to_purge)} profil(s) ? [oui/non]: ')
            if confirm.lower() not in ['oui', 'o', 'yes', 'y']:
                self.stdout.write(self.style.WARNING('❌ Purge annulée'))
                return
        
        # Purger les données
        self.stdout.write('\n🗑️  Purge en cours...')
        purged_count = 0
        
        with transaction.atomic():
            for person in persons_to_purge:
                matricule = person.matricule
                
                # Log audit avant suppression
                AuditLog.objects.create(
                    action='DATA_PURGE',
                    user=None,
                    target_type='Person',
                    target_id=str(person.uuid),
                    target_matricule=person.matricule,
                    result_status='SUCCESS',
                    details={
                        'reason': 'Data retention policy',
                        'retention_date': person.data_retention_date.isoformat() if person.data_retention_date else None,
                        'images_deleted': person.biometric_images.count(),
                        'encodings_deleted': person.face_encodings.count(),
                    }
                )
                
                # Supprimer (CASCADE delete images et encodings)
                person.delete()
                purged_count += 1
                self.stdout.write(f'  ✅ Purgé: {matricule}')
        
        self.stdout.write(
            self.style.SUCCESS(f'\n✅ Purge terminée: {purged_count} profil(s) supprimé(s)')
        )
        
        # Statistiques finales
        remaining_persons = Person.objects.count()
        self.stdout.write(f'📊 Profils restants: {remaining_persons}')

