from fastapi import HTTPException, Request
from starlette.middleware.base import BaseHTTPMiddleware
from starlette.status import HTTP_429_TOO_MANY_REQUESTS
import time
from collections import defaultdict
from typing import Dict, List

class RateLimiterMiddleware(BaseHTTPMiddleware):
    """
    Middleware simple pour limiter le taux de requêtes
    """
    def __init__(self, app, max_requests: int = 100, time_window: int = 60):
        super().__init__(app)
        self.max_requests = max_requests
        self.time_window = time_window
        self.requests: Dict[str, List[float]] = defaultdict(list)
    
    async def dispatch(self, request: Request, call_next):
        # Obtenir l'adresse IP du client
        client_ip = request.client.host if request.client else "unknown"
        
        current_time = time.time()
        
        # Nettoyer les anciennes requêtes
        self.requests[client_ip] = [
            req_time for req_time in self.requests[client_ip]
            if current_time - req_time < self.time_window
        ]
        
        # Vérifier si le client a dépassé la limite
        if len(self.requests[client_ip]) >= self.max_requests:
            raise HTTPException(
                status_code=HTTP_429_TOO_MANY_REQUESTS,
                detail="Trop de requêtes. Veuillez réessayer plus tard."
            )
        
        # Ajouter la requête actuelle
        self.requests[client_ip].append(current_time)
        
        # Continuer le traitement
        response = await call_next(request)
        return response