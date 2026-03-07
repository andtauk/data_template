"""
Serviço centralizado de logging usando loguru.

Uso:
    from src.logging import get_logger

    logger = get_logger(__name__)
    logger.info("Mensagem de log")
    logger.debug("Debug com contexto", user_id=123)
"""

import sys
from typing import TYPE_CHECKING

from loguru import logger

if TYPE_CHECKING:
    from loguru import Logger

from src.config import DEBUG, LOG_DIR, LOG_FORMAT, LOG_RETENTION, LOG_ROTATION

# Remove o handler padrão do loguru
logger.remove()

# Determina o nível de log baseado na flag DEBUG
_log_level = "DEBUG" if DEBUG else "INFO"

# Handler para console (colorido)
logger.add(
    sys.stderr,
    level=_log_level,
    format=LOG_FORMAT,
    colorize=True,
    backtrace=True,
    diagnose=DEBUG,  # Mostra valores de variáveis apenas em debug
)

# Handler para arquivo (com rotação)
LOG_DIR.mkdir(parents=True, exist_ok=True)

logger.add(
    LOG_DIR / "app.log",
    level=_log_level,
    format=LOG_FORMAT,
    rotation=LOG_ROTATION,
    retention=LOG_RETENTION,
    compression="gz",  # Comprime logs antigos
    backtrace=True,
    diagnose=False,  # Não expõe variáveis em arquivo
)


def get_logger(name: str) -> "Logger":
    """Retorna um logger com contexto de módulo.

    Args:
        name: Nome do módulo (tipicamente __name__).

    Returns:
        Logger configurado com bind do nome do módulo.

    Example:
        >>> logger = get_logger(__name__)
        >>> logger.info("Processando dados")
    """
    return logger.bind(module=name)


# Exporta o logger base também para uso direto
__all__ = ["get_logger", "logger"]
