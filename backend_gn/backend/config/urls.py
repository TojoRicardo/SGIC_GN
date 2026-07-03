"""
URL Configuration for SGIC (Intelligent Criminal Management System)

Routes globales - Global URL routing
"""
from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from django.views.generic import RedirectView
from rest_framework import permissions
from drf_yasg.views import get_schema_view
from drf_yasg import openapi

# Swagger/OpenAPI documentation configuration
schema_view = get_schema_view(
    openapi.Info(
        title="SGIC API",
        default_version='v1',
        description="API Documentation for Intelligent Criminal Management System",
        terms_of_service="https://www.sgic.dz/terms/",
        contact=openapi.Contact(email="contact@sgic.dz"),
        license=openapi.License(name="Proprietary License"),
    ),
    public=True,
    permission_classes=(permissions.AllowAny,),
)

urlpatterns = [
    # Root URL - Redirect to API documentation
    path('', RedirectView.as_view(url='/api/docs/', permanent=False), name='home'),
    
    # Admin interface
    path('admin/', admin.site.urls),
    
    # API Documentation
    path('api/docs/', schema_view.with_ui('swagger', cache_timeout=0), name='schema-swagger-ui'),
    path('api/redoc/', schema_view.with_ui('redoc', cache_timeout=0), name='schema-redoc'),
    
    # API endpoints - Points de terminaison de l'API
    path('api/referentiels/', include('referentiels.urls')),  # 📚 Reference tables
    path('api/auth/', include('authentication.urls')),  # 🔐 Authentication and users
    path('api/criminals/', include('criminal.urls')),  # 👮 Criminal management
    path('api/investigations/', include('investigation.urls')),  # 🔍 Investigations
    path('api/evidence/', include('evidence.urls')),  # 🧾 Evidence management
    path('api/biometrics/', include('biometrics.urls')),  # 🧬 Biometric data
    path('api/ai/', include('ai_integration.urls')),  # 🤖 AI analysis
    path('api/reports/', include('reports.urls')),  # 📊 Reports and statistics
    path('api/audit/', include('audit.urls')),  # 🧾 Audit logs
    path('api/notifications/', include('notifications.urls')),  # 🔔 Notifications
]

# Serve media files in development
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)

# Customize admin site
admin.site.site_header = "SGIC Administration"
admin.site.site_title = "SGIC Admin Portal"
admin.site.index_title = "Bienvenue sur le portail d'administration SGIC"

