"""
URLs pour le module Biometrie
"""
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (
    BiometriePhotoViewSet,
    BiometrieEmpreinteViewSet,
    BiometrieScanResultatViewSet,
    BiometrieStatistiquesViewSet,
    ReconnaissanceFacialeViewSet,
    BiometrieHistoriqueViewSet
)

# Créer le router pour les ViewSets
router = DefaultRouter()
router.register(r'photos', BiometriePhotoViewSet, basename='biometrie-photo')
router.register(r'empreintes', BiometrieEmpreinteViewSet, basename='biometrie-empreinte')
router.register(r'scans', BiometrieScanResultatViewSet, basename='biometrie-scan')
router.register(r'statistiques', BiometrieStatistiquesViewSet, basename='biometrie-statistiques')
router.register(r'reconnaissance-faciale', ReconnaissanceFacialeViewSet, basename='reconnaissance-faciale')
router.register(r'historique', BiometrieHistoriqueViewSet, basename='biometrie-historique')

urlpatterns = [
    path('', include(router.urls)),
]

"""
Liste des endpoints disponibles:

PHOTOS BIOMÉTRIQUES:
- GET    /api/biometrie/photos/                        Liste des photos
- POST   /api/biometrie/photos/                        Créer une photo (avec encodage auto)
- GET    /api/biometrie/photos/{id}/                   Détails d'une photo
- PUT    /api/biometrie/photos/{id}/                   Modifier une photo
- DELETE /api/biometrie/photos/{id}/                   Supprimer une photo (simple)
- POST   /api/biometrie/photos/{id}/supprimer_securise/ Suppression sécurisée (avec confirmation)
- POST   /api/biometrie/photos/{id}/definir_principale/ Définir comme principale
- POST   /api/biometrie/photos/{id}/activer/           Activer une photo
- POST   /api/biometrie/photos/{id}/desactiver/        Désactiver une photo
- GET    /api/biometrie/photos/par_criminel/           Photos par criminel (?criminel_id=)
- GET    /api/biometrie/photos/historique/             Historique des modifications

EMPREINTES DIGITALES:
- GET    /api/biometrie/empreintes/                    Liste des empreintes
- POST   /api/biometrie/empreintes/                    Créer une empreinte
- GET    /api/biometrie/empreintes/{id}/               Détails d'une empreinte
- PUT    /api/biometrie/empreintes/{id}/               Modifier une empreinte
- DELETE /api/biometrie/empreintes/{id}/               Supprimer une empreinte
- POST   /api/biometrie/empreintes/{id}/activer/       Activer une empreinte
- POST   /api/biometrie/empreintes/{id}/desactiver/    Désactiver une empreinte
- GET    /api/biometrie/empreintes/par_criminel/       Empreintes par criminel (?criminel_id=)
- GET    /api/biometrie/empreintes/statistiques_main/  Stats par main (droite/gauche)

SCANS ET RÉSULTATS:
- GET    /api/biometrie/scans/                         Liste des scans
- POST   /api/biometrie/scans/                         Créer un scan
- GET    /api/biometrie/scans/{id}/                    Détails d'un scan
- GET    /api/biometrie/scans/statistiques/            Statistiques globales
- GET    /api/biometrie/scans/recents/                 Scans récents (?limit=)
- POST   /api/biometrie/scans/{id}/marquer_termine/    Marquer comme terminé
- POST   /api/biometrie/scans/{id}/marquer_echec/      Marquer comme échoué

RECONNAISSANCE FACIALE:
- POST   /api/biometrie/reconnaissance-faciale/rechercher/
         Rechercher un visage dans la BD
         Body: image, seuil_confiance, limite_resultats, sauvegarder_resultat
         
- POST   /api/biometrie/reconnaissance-faciale/comparer_avec_criminel/
         Comparer une image avec un criminel spécifique
         Body: image, criminel_id, seuil_confiance
         
- POST   /api/biometrie/reconnaissance-faciale/generer_encodage/
         Générer un encodage facial
         Body: image
         
- POST   /api/biometrie/reconnaissance-faciale/mettre_a_jour_encodages/
         Recalculer les encodages faciaux
         Body: criminel_id (optionnel)

HISTORIQUE ET AUDIT:
- GET    /api/biometrie/historique/                    Liste complète de l'historique
- GET    /api/biometrie/historique/{id}/               Détails d'une entrée
- GET    /api/biometrie/historique/par_criminel/       Historique par criminel (?criminel_id=)
- GET    /api/biometrie/historique/par_utilisateur/    Historique par utilisateur (?utilisateur_id=)
- GET    /api/biometrie/historique/statistiques/       Statistiques de l'historique

STATISTIQUES:
- GET    /api/biometrie/statistiques/                  Statistiques globales
- GET    /api/biometrie/statistiques/globales/         Alias pour statistiques globales

FILTRES DISPONIBLES:
- Photos: ?criminel=X, ?type=face
- Empreintes: ?criminel=X, ?doigt=pouce_droit
- Scans: ?type=facial, ?statut=termine, ?criminel=X, ?valide=true
- Historique: ?type_objet=photo, ?objet_id=X, ?criminel_id=X, ?action=creation, ?utilisateur_id=X
"""

