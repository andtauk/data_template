"""
Configurações centralizadas do projeto.
"""

from pathlib import Path

# Diretório raiz do projeto
PROJECT_ROOT = Path(__file__).parent.parent

# Caminhos de dados
DATA_DIR = PROJECT_ROOT / "data"
RAW_DATA_DIR = DATA_DIR / "raw"
PROCESSED_DATA_DIR = DATA_DIR / "processed"
EXTERNAL_DATA_DIR = DATA_DIR / "external"

# Configurações de ambiente (exemplo)
# Você pode usar python-dotenv para carregar de .env
DEBUG = True

# Configurações de logging
LOG_DIR = PROJECT_ROOT / "logs"
LOG_ROTATION = "10 MB"  # Rotaciona após atingir este tamanho
LOG_RETENTION = "7 days"  # Mantém logs por este período
LOG_FORMAT = (
    "<green>{time:YYYY-MM-DD HH:mm:ss}</green> | "
    "<level>{level: <8}</level> | "
    "<cyan>{extra[module]}</cyan>:<cyan>{function}</cyan>:<cyan>{line}</cyan> | "
    "<level>{message}</level>"
)
