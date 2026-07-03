from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from rest_framework_simplejwt.views import TokenRefreshView
from django.http import JsonResponse

def api_home(request):
    """Page d'accueil de l'API"""
    return JsonResponse({
        'message': 'Bienvenue sur l\'API SGIC Gendarmerie Nationale',
        'version': '1.0.0',
        'status': 'running',
        'endpoints': {
            'admin': '/admin/',
            'utilisateurs': {
                'base': '/api/utilisateur/',
                'login': '/api/utilisateur/login/',
                'logout': '/api/utilisateur/logout/',
                'register': '/api/utilisateur/register/',
                'list': '/api/utilisateur/utilisateurs/',
                'roles': '/api/utilisateur/roles/',
            },
            'criminels': {
                'base': '/api/criminel/',
                'fiches': '/api/criminel/fiches-criminelles/',
                'infractions': '/api/criminel/infractions/',
                'types_infractions': '/api/criminel/types-infractions/',
                'statuts_fiche': '/api/criminel/statuts-fiche/',
                'statuts_affaire': '/api/criminel/statuts-affaire/',
            },
            'notifications': {
                'base': '/api/notifications/',
                'non_lues': '/api/notifications/non_lues/',
                'count': '/api/notifications/count_non_lues/',
                'marquer_lue': '/api/notifications/{id}/marquer_lue/',
                'marquer_toutes': '/api/notifications/marquer_toutes_lues/',
                'tester': '/api/notifications/tester/',
            },
            'biometrie': {
                'base': '/api/biometrie/',
                'photos': '/api/biometrie/photos/',
                'empreintes': '/api/biometrie/empreintes/',
                'photos_par_criminel': '/api/biometrie/photos/par_criminel/?criminel_id={id}',
                'empreintes_par_criminel': '/api/biometrie/empreintes/par_criminel/?criminel_id={id}',
            },
            'ia': {
                'base': '/api/ia/',
            },
            'auth': {
                'token_refresh': '/api/auth/token/refresh/',
            },
            'media': '/media/',
            'static': '/static/',
        },
        'documentation': {
            'frontend': 'http://localhost:3002/',
            'admin': 'http://127.0.0.1:8000/admin/',
        }
    }, json_dumps_params={'indent': 2, 'ensure_ascii': False})

urlpatterns = [
    path('', api_home, name='api_home'),
    path('admin/', admin.site.urls),
    
    # API endpoints avec le préfixe /api/
    path('api/utilisateur/', include('Utilisateur.urls')),
    path('api/criminel/', include('Criminel.urls')),
    path('api/notifications/', include('Notification.urls')),
    path('api/biometrie/', include('Biometrie.urls_simple')),
    path('api/reports/', include('Reports.urls')),
    path('api/ia/', include('intelligence_artificielle.urls')),
    
    # Endpoint pour rafraîchir le token JWT
    path('api/auth/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
]

# Servir les fichiers médias en mode développement
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
