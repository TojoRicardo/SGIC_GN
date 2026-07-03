"""
Template tags personnalisés pour l'application centralisation
"""

import json
from django import template

register = template.Library()


@register.filter
def jsonify(value):
    """
    Convertit un objet Python en JSON formaté
    """
    try:
        return json.dumps(value, indent=2, ensure_ascii=False)
    except (TypeError, ValueError):
        return str(value)


@register.filter
def json_pretty(value):
    """
    Affiche un objet Python sous forme de JSON formaté avec indentation
    """
    try:
        if isinstance(value, str):
            # Si c'est déjà une chaîne JSON, la parser puis la reformater
            parsed = json.loads(value)
            return json.dumps(parsed, indent=2, ensure_ascii=False)
        else:
            # Sinon, convertir directement en JSON
            return json.dumps(value, indent=2, ensure_ascii=False)
    except (TypeError, ValueError, json.JSONDecodeError):
        return str(value)

