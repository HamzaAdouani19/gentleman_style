"""
Configuration package - Gestion de la base de données et paramètres
"""

from .db import connect_to_mongo, close_mongo_connection, client, db

__all__ = [
    'connect_to_mongo',
    'close_mongo_connection',
    'client',
    'db'
]