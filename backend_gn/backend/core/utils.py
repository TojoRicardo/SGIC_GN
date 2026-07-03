"""
Global utility functions
"""
import hashlib
import uuid
from datetime import datetime, timedelta
from typing import Any, Dict


def generate_unique_code(prefix: str = '') -> str:
    """
    Génère un code unique
    """
    unique_id = str(uuid.uuid4())[:8].upper()
    timestamp = datetime.now().strftime('%Y%m%d')
    
    if prefix:
        return f"{prefix}-{timestamp}-{unique_id}"
    return f"{timestamp}-{unique_id}"


def hash_data(data: str) -> str:
    """
    Hash des données avec SHA256
    """
    return hashlib.sha256(data.encode()).hexdigest()


def format_phone_number(phone: str) -> str:
    """
    Formate un numéro de téléphone
    """
    # Enlever tous les caractères non numériques
    phone = ''.join(filter(str.isdigit, phone))
    
    # Format algérien: +213 XX XX XX XX XX
    if len(phone) == 10 and phone.startswith('0'):
        phone = '213' + phone[1:]
    
    return phone


def calculate_age(birth_date) -> int:
    """
    Calcule l'âge à partir d'une date de naissance
    """
    if not birth_date:
        return None
    
    today = datetime.now().date()
    age = today.year - birth_date.year
    
    if today.month < birth_date.month or (today.month == birth_date.month and today.day < birth_date.day):
        age -= 1
    
    return age


def sanitize_filename(filename: str) -> str:
    """
    Nettoie un nom de fichier
    """
    import re
    
    # Enlever les caractères spéciaux
    filename = re.sub(r'[^\w\s.-]', '', filename)
    
    # Remplacer les espaces par des underscores
    filename = filename.replace(' ', '_')
    
    return filename


def get_client_ip(request) -> str:
    """
    Récupère l'adresse IP du client depuis la requête
    """
    x_forwarded_for = request.META.get('HTTP_X_FORWARDED_FOR')
    if x_forwarded_for:
        ip = x_forwarded_for.split(',')[0]
    else:
        ip = request.META.get('REMOTE_ADDR')
    return ip


def build_response_data(success: bool = True, message: str = '', data: Any = None, errors: Dict = None) -> Dict:
    """
    Construit une réponse API standardisée
    """
    response = {
        'success': success,
        'message': message,
    }
    
    if data is not None:
        response['data'] = data
    
    if errors:
        response['errors'] = errors
    
    return response


def generate_qr_code(data: str, filename: str) -> str:
    """
    Génère un QR code
    
    TODO: Implémenter avec qrcode ou python-qrcode
    """
    """
    import qrcode
    
    qr = qrcode.QRCode(
        version=1,
        error_correction=qrcode.constants.ERROR_CORRECT_L,
        box_size=10,
        border=4,
    )
    qr.add_data(data)
    qr.make(fit=True)
    
    img = qr.make_image(fill_color="black", back_color="white")
    img.save(filename)
    
    return filename
    """
    pass

