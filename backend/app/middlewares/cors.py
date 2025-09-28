from fastapi.middleware.cors import CORSMiddleware
from fastapi import FastAPI
import os

def add_cors_middleware(app: FastAPI):
    """
    Configuration du middleware CORS
    """
    # Liste des origines autorisées
    origins = [
        "http://localhost:3000",  # React dev server
        "http://127.0.0.1:3000",
        "http://localhost:8000",  # FastAPI dev server
        "http://127.0.0.1:8000",
    ]
    
    # Ajouter des origines depuis les variables d'environnement
    frontend_url = os.getenv("FRONTEND_URL")
    if frontend_url:
        origins.append(frontend_url)
    
    backend_url = os.getenv("BACKEND_URL")
    if backend_url:
        origins.append(backend_url)
    
    app.add_middleware(
        CORSMiddleware,
        allow_origins=origins,
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
        expose_headers=["*"]
    )