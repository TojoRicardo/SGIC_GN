"""
Admin configuration for ai_integration app
"""
from django.contrib import admin
from .models import PredictionIA, ResultatAnalyse


@admin.register(PredictionIA)
class PredictionIAAdmin(admin.ModelAdmin):
    list_display = [
        'titre', 'type_prediction', 'score_confiance',
        'validee', 'created_at', 'created_by'
    ]
    list_filter = ['type_prediction', 'validee', 'created_at']
    search_fields = ['titre', 'description']
    readonly_fields = ['created_by', 'created_at', 'updated_at']


@admin.register(ResultatAnalyse)
class ResultatAnalyseAdmin(admin.ModelAdmin):
    list_display = [
        'titre', 'type_analyse', 'accuracy',
        'date_analyse', 'analyste', 'duree_execution'
    ]
    list_filter = ['type_analyse', 'date_analyse']
    search_fields = ['titre', 'description']
    readonly_fields = ['date_analyse']

