"""
Serviço de sessões - exemplo de uso do logging.
"""

from src.logging import get_logger

logger = get_logger(__name__)


class SessionService:
    """Serviço para gerenciar sessões de usuário."""

    def __init__(self) -> None:
        logger.info("SessionService inicializado")

    def criar_sessao(self, usuario_id: str) -> dict:
        """Cria uma nova sessão para o usuário.

        Args:
            usuario_id: ID único do usuário.

        Returns:
            Dados da sessão criada.
        """
        logger.debug("Criando sessão", usuario_id=usuario_id)

        sessao = {
            "usuario_id": usuario_id,
            "ativa": True,
        }

        logger.info("Sessão criada com sucesso", usuario_id=usuario_id)
        return sessao

    def encerrar_sessao(self, sessao_id: str) -> None:
        """Encerra uma sessão existente.

        Args:
            sessao_id: ID da sessão a encerrar.
        """
        logger.info("Encerrando sessão", sessao_id=sessao_id)
        # Implementação aqui...
        logger.debug("Sessão encerrada", sessao_id=sessao_id)
