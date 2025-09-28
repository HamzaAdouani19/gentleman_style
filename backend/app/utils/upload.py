import os
import uuid
from fastapi import UploadFile, HTTPException, status
from typing import Optional
from pathlib import Path

# Configuration
UPLOAD_DIR = os.getenv("UPLOAD_DIR", "uploads")
ALLOWED_IMAGE_TYPES = ["image/jpeg", "image/png", "image/gif", "image/webp"]
MAX_FILE_SIZE = 5 * 1024 * 1024  # 5MB

def ensure_upload_dir():
    """
    S'assure que le répertoire de téléchargement existe
    """
    Path(UPLOAD_DIR).mkdir(exist_ok=True)

async def save_upload_file(upload_file: UploadFile, subdirectory: str = "") -> Optional[str]:
    """
    Sauvegarde un fichier téléchargé et retourne le chemin relatif
    """
    # Vérifier le type de fichier
    if upload_file.content_type not in ALLOWED_IMAGE_TYPES:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Type de fichier non autorisé"
        )
    
    # Vérifier la taille du fichier
    contents = await upload_file.read()
    if len(contents) > MAX_FILE_SIZE:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Fichier trop volumineux"
        )
    
    await upload_file.seek(0)  # Reset file pointer
    
    # Créer le répertoire si nécessaire
    ensure_upload_dir()
    upload_path = Path(UPLOAD_DIR)
    if subdirectory:
        upload_path = upload_path / subdirectory
        upload_path.mkdir(exist_ok=True)
    
    # Générer un nom de fichier unique
    file_extension = Path(upload_file.filename).suffix if upload_file.filename else ".jpg"
    unique_filename = f"{uuid.uuid4()}{file_extension}"
    file_path = upload_path / unique_filename
    
    # Sauvegarder le fichier
    with open(file_path, "wb") as buffer:
        buffer.write(contents)
    
    # Retourner le chemin relatif
    relative_path = str(file_path.relative_to(UPLOAD_DIR))
    return relative_path

def delete_file(file_path: str) -> bool:
    """
    Supprime un fichier du système de fichiers
    """
    try:
        full_path = Path(UPLOAD_DIR) / file_path
        if full_path.exists():
            full_path.unlink()
            return True
        return False
    except:
        return False

def get_file_url(file_path: str) -> Optional[str]:
    """
    Retourne l'URL complète d'un fichier
    """
    if not file_path:
        return None
    
    base_url = os.getenv("BASE_URL", "http://localhost:8000")
    return f"{base_url}/uploads/{file_path}"