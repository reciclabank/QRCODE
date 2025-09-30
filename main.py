"""
Sistema Principal - QR Code Jacking TCC
======================================

Ponto de entrada principal do sistema migrado para Python.
"""

import asyncio
import sys
from pathlib import Path

# Adicionar src ao path
sys.path.insert(0, str(Path(__file__).parent / "src"))

from loguru import logger
from src.config import settings
from src.attacker_system import AttackerSystem
from src.mcp_integration import mcp_manager


async def main():
    """Função principal do sistema."""
    try:
        # Configurar logging
        logger.add(
            "logs/main.log",
            rotation="10 MB",
            retention="5 days",
            level=settings.logging.level,
            format="{time:YYYY-MM-DD HH:mm:ss} | {level} | {name} | {message}",
        )

        logger.info("=== INICIANDO SISTEMA QR CODE JACKING TCC ===")
        logger.info(f"Versão: {settings.app_version}")
        logger.info(
            f"Ambiente: {'Desenvolvimento' if settings.server.debug else 'Produção'}"
        )

        # Inicializar MCP Manager
        logger.info("Inicializando MCP Manager...")
        await mcp_manager.initialize()

        # Inicializar sistema atacante
        logger.info("Inicializando sistema atacante...")
        attacker = AttackerSystem()

        # Iniciar servidor
        logger.info(
            f"Servidor iniciando em http://{settings.server.host}:{settings.server.port}"
        )
        await attacker.start_server()

    except KeyboardInterrupt:
        logger.info("Sistema interrompido pelo usuário")
    except Exception as e:
        logger.error(f"Erro fatal: {str(e)}")
        raise
    finally:
        logger.info("=== SISTEMA FINALIZADO ===")


if __name__ == "__main__":
    asyncio.run(main())
