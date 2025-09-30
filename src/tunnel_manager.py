"""
Gerenciador de Túnel Ngrok - QR Code Jacking TCC
================================================

Gerencia conexões de túnel ngrok para acesso externo.
"""

import asyncio
import subprocess

from loguru import logger

from .config import settings


class NgrokTunnelManager:
    """Gerenciador de túneis ngrok."""

    def __init__(self):
        self.process: subprocess.Popen | None = None
        self.public_url: str | None = None
        self.is_running = False

    async def start_tunnel(self, port: int = 8080) -> str | None:
        """
        Inicia túnel ngrok na porta especificada.

        Args:
            port: Porta local para expor

        Returns:
            URL pública do túnel ou None se falhar
        """
        try:
            # Verificar se ngrok está instalado
            ngrok_path = self._get_ngrok_path()
            if not ngrok_path:
                logger.error("Ngrok não encontrado. Instale com: winget install ngrok.ngrok")
                return None

            # Verificar authtoken
            if not settings.tunnel.ngrok_authtoken:
                logger.warning(
                    "Ngrok authtoken não configurado. Configure em .env: NGROK_AUTHTOKEN=seu_token"
                )

            # Iniciar ngrok
            cmd = [ngrok_path, "http", str(port), "--log=stdout"]
            self.process = subprocess.Popen(
                cmd,
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                text=True,
            )

            # Aguardar inicialização e obter URL
            await asyncio.sleep(3)

            # Obter URL da API do ngrok
            self.public_url = await self._get_public_url()

            if self.public_url:
                self.is_running = True
                logger.info(f"Túnel ngrok iniciado: {self.public_url}")
                return self.public_url
            else:
                logger.error("Falha ao obter URL pública do ngrok")
                return None

        except Exception as e:
            logger.error(f"Erro ao iniciar túnel ngrok: {e!s}")
            return None

    async def _get_public_url(self) -> str | None:
        """Obtém URL pública do ngrok via API local."""
        try:
            import httpx

            async with httpx.AsyncClient() as client:
                response = await client.get("http://127.0.0.1:4040/api/tunnels")
                if response.status_code == 200:
                    data = response.json()
                    tunnels = data.get("tunnels", [])
                    if tunnels:
                        return tunnels[0].get("public_url")
        except Exception as e:
            logger.error(f"Erro ao obter URL do ngrok: {e!s}")

        return None

    def _get_ngrok_path(self) -> str | None:
        """Detecta caminho do ngrok."""
        import shutil
        from pathlib import Path

        # Tentar encontrar ngrok no PATH
        ngrok = shutil.which("ngrok")
        if ngrok:
            return ngrok

        # Caminhos comuns do winget
        common_paths = [
            r"C:\Users\italo\AppData\Local\Microsoft\WinGet\Packages\Ngrok.Ngrok_Microsoft.Winget.Source_8wekyb3d8bbwe\ngrok.exe",
            r"C:\Program Files\ngrok\ngrok.exe",
            r"C:\ngrok\ngrok.exe",
        ]

        for path in common_paths:
            if Path(path).exists():
                return path

        return None

    async def stop_tunnel(self):
        """Para o túnel ngrok."""
        if self.process:
            self.process.terminate()
            try:
                self.process.wait(timeout=5)
            except subprocess.TimeoutExpired:
                self.process.kill()

            self.is_running = False
            self.public_url = None
            logger.info("Túnel ngrok parado")

    def get_status(self) -> dict:
        """Retorna status do túnel."""
        return {
            "is_running": self.is_running,
            "public_url": self.public_url,
            "process_running": self.process is not None
            and self.process.poll() is None,
        }


# Instância global
tunnel_manager = NgrokTunnelManager()
