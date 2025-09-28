from datetime import datetime
from decimal import Decimal
from typing import Any, Union

def format_price(price: Union[float, Decimal, int]) -> str:
    """
    Formate un prix avec deux décimales
    """
    if isinstance(price, (int, float)):
        price = Decimal(str(price))
    
    return f"{price:.2f}"

def format_date(date: datetime, format_str: str = "%Y-%m-%d %H:%M:%S") -> str:
    """
    Formate une date selon le format spécifié
    """
    return date.strftime(format_str)

def format_currency(amount: Union[float, Decimal, int], currency: str = "€") -> str:
    """
    Formate un montant en devise
    """
    return f"{format_price(amount)} {currency}"

def truncate_text(text: str, max_length: int = 100, suffix: str = "...") -> str:
    """
    Tronque un texte à la longueur spécifiée
    """
    if len(text) <= max_length:
        return text
    
    return text[:max_length - len(suffix)] + suffix

def format_file_size(size_bytes: int) -> str:
    """
    Formate une taille de fichier en unités lisibles
    """
    for unit in ['B', 'KB', 'MB', 'GB']:
        if size_bytes < 1024.0:
            return f"{size_bytes:.1f} {unit}"
        size_bytes /= 1024.0
    return f"{size_bytes:.1f} TB"