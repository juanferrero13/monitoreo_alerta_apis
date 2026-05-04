import requests
import logging

from tenacity import retry, stop_after_attempt, wait_exponential
from config import TIMEOUT, MAX_RETRIES

# 2. Creamos el logger para este archivo específico
logger = logging.getLogger(__name__)


# decorador para el retry
@retry(
    stop=stop_after_attempt(MAX_RETRIES),  # Reintenta hasta 5 veces
    wait=wait_exponential(
        multiplier=1, min=2, max=10
    ),  # Espera 2s, 4s, 8s... hasta un máx de 10s
)
def fetch_data(url):

    logger.info(f"Iniciando peticion a la API: {url}")
    try:
        response = requests.get(url, timeout=TIMEOUT)
        response.raise_for_status()
        data = response.json()
        return data
    except requests.exceptions.RequestException as e:
        logger.error("Error en la petición a %s: %s", url, e)
        raise
