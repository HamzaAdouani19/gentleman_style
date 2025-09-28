import bcrypt
from typing import Union

def hash_password(password: Union[str, bytes]) -> str:
    """
    Hache un mot de passe avec bcrypt
    """
    if isinstance(password, str):
        password = password.encode('utf-8')
    
    salt = bcrypt.gensalt()
    hashed = bcrypt.hashpw(password, salt)
    return hashed.decode('utf-8')

def verify_password(plain_password: Union[str, bytes], hashed_password: str) -> bool:
    """
    Vérifie si un mot de passe correspond au hash
    """
    if isinstance(plain_password, str):
        plain_password = plain_password.encode('utf-8')
    
    if isinstance(hashed_password, str):
        hashed_password = hashed_password.encode('utf-8')
    
    return bcrypt.checkpw(plain_password, hashed_password)