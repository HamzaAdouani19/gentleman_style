import re
from typing import Optional
from fastapi import HTTPException, status

def validate_email(email: str) -> bool:
    """
    Valide une adresse email
    """
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return bool(re.match(pattern, email))

def validate_password(password: str) -> tuple[bool, Optional[str]]:
    """
    Valide un mot de passe selon plusieurs critères
    """
    if len(password) < 8:
        return False, "Le mot de passe doit contenir au moins 8 caractères"
    
    if not any(char.isdigit() for char in password):
        return False, "Le mot de passe doit contenir au moins un chiffre"
    
    if not any(char.isupper() for char in password):
        return False, "Le mot de passe doit contenir au moins une majuscule"
    
    if not any(char.islower() for char in password):
        return False, "Le mot de passe doit contenir au moins une minuscule"
    
    return True, None

def validate_phone_number(phone: str) -> bool:
    """
    Valide un numéro de téléphone
    """
    # Pattern simple pour les numéros internationaux
    pattern = r'^\+?[1-9]\d{1,14}$'
    return bool(re.match(pattern, phone))

def sanitize_input(input_string: str, max_length: int = 255) -> str:
    """
    Nettoie une chaîne de caractères pour prévenir les injections
    """
    if not input_string:
        return ""
    
    # Échapper les caractères spéciaux
    sanitized = input_string.strip()
    sanitized = sanitized.replace("<", "&lt;").replace(">", "&gt;")
    sanitized = sanitized.replace("'", "&#39;").replace('"', "&#34;")
    
    # Limiter la longueur
    if len(sanitized) > max_length:
        sanitized = sanitized[:max_length]
    
    return sanitized