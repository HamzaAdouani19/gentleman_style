import time
import logging
from fastapi import Request
from starlette.middleware.base import BaseHTTPMiddleware

logger = logging.getLogger(__name__)

class LoggingMiddleware(BaseHTTPMiddleware):
    """
    Middleware pour logger les requêtes et réponses
    """
    async def dispatch(self, request: Request, call_next):
        # Log de la requête entrante
        start_time = time.time()
        
        logger.info(f"Requête entrante: {request.method} {request.url.path}")
        
        if request.client:
            logger.debug(f"Client: {request.client.host}:{request.client.port}")
        
        # Traitement de la requête
        try:
            response = await call_next(request)
        except Exception as e:
            # Log des erreurs
            process_time = time.time() - start_time
            logger.error(f"Erreur lors du traitement: {str(e)} - Temps: {process_time:.2f}s")
            raise e
        
        # Log de la réponse
        process_time = time.time() - start_time
        logger.info(f"Réponse: {response.status_code} - Temps: {process_time:.2f}s")
        
        return response