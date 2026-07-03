from django.urls import path
from .views import FicheCriminellePDFView

urlpatterns = [
    path('fiche-criminelle-pdf/<int:criminel_id>/', FicheCriminellePDFView.as_view(), name='fiche-criminelle-pdf'),
]

