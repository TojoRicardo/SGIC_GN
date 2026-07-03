"""
Filters for criminal app
"""
import django_filters
from .models import Criminal


class CriminalFilter(django_filters.FilterSet):
    """
    Filtres personnalisés pour les recherches de criminels
    """
    nom = django_filters.CharFilter(lookup_expr='icontains')
    prenom = django_filters.CharFilter(lookup_expr='icontains')
    date_naissance_min = django_filters.DateFilter(field_name='date_naissance', lookup_expr='gte')
    date_naissance_max = django_filters.DateFilter(field_name='date_naissance', lookup_expr='lte')
    niveau_dangerosité_min = django_filters.NumberFilter(field_name='niveau_dangerosité', lookup_expr='gte')
    
    class Meta:
        model = Criminal
        fields = ['sexe', 'status', 'wilaya', 'commune']

