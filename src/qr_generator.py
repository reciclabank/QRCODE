"""
Gerador de QR Code para QR Code Jacking TCC
===========================================

Gera QR codes maliciosos que direcionam para o agente móvel.
"""

import base64
import time
from io import BytesIO
from pathlib import Path

import qrcode
from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.templating import Jinja2Templates
from loguru import logger

from .config import settings


class QRCodeGenerator:
    """Gerador de QR codes para o sistema de ataque."""

    def __init__(self):
        self.templates = Jinja2Templates(directory="templates")
        self.qr_codes_dir = Path("qr_codes")
        self.qr_codes_dir.mkdir(exist_ok=True)

    def generate_qr_code(
        self, url: str, filename: str | None = None
    ) -> tuple[str, str]:
        """
        Gera um QR code para a URL fornecida.

        Args:
            url: URL para codificar no QR code
            filename: Nome do arquivo (opcional)

        Returns:
            Tuple com (caminho_do_arquivo, dados_base64)
        """
        try:
            # Configurar QR code
            qr = qrcode.QRCode(
                version=1,
                error_correction=qrcode.constants.ERROR_CORRECT_M,
                box_size=settings.qr_code.size,
                border=settings.qr_code.border,
            )

            # Adicionar dados
            qr.add_data(url)
            qr.make(fit=True)

            # Criar imagem
            img = qr.make_image(fill_color="black", back_color="white")

            # Gerar nome do arquivo se não fornecido
            if not filename:
                timestamp = int(time.time())
                filename = f"qr_code_{timestamp}.png"

            # Salvar arquivo
            file_path = self.qr_codes_dir / filename
            img.save(file_path)

            # Converter para base64
            buffer = BytesIO()
            img.save(buffer, format="PNG")
            img_base64 = base64.b64encode(buffer.getvalue()).decode()

            logger.info(f"QR code gerado: {file_path}")

            return str(file_path), img_base64

        except Exception as e:
            logger.error(f"Erro ao gerar QR code: {e!s}")
            raise HTTPException(
                status_code=500, detail=f"Erro ao gerar QR code: {e!s}"
            )

    def generate_malicious_qr(
        self, server_url: str, device_id: str | None = None
    ) -> tuple[str, str]:
        """
        Gera QR code malicioso para o agente móvel.

        Args:
            server_url: URL do servidor atacante
            device_id: ID do dispositivo (opcional)

        Returns:
            Tuple com (caminho_do_arquivo, dados_base64)
        """
        try:
            # URL do agente móvel
            mobile_agent_url = f"{server_url}/mobile-agent"

            # Adicionar parâmetros se necessário
            if device_id:
                mobile_agent_url += f"?device_id={device_id}"

            # Gerar QR code
            filename = f"malicious_qr_{int(time.time())}.png"
            file_path, img_base64 = self.generate_qr_code(mobile_agent_url, filename)

            logger.info(f"QR code malicioso gerado para: {mobile_agent_url}")

            return file_path, img_base64

        except Exception as e:
            logger.error(f"Erro ao gerar QR code malicioso: {e!s}")
            raise HTTPException(
                status_code=500, detail=f"Erro ao gerar QR code malicioso: {e!s}"
            )

    def create_qr_generator_app(self) -> FastAPI:
        """Cria aplicação FastAPI para geração de QR codes."""

        app = FastAPI(
            title="QR Code Generator",
            description="Gerador de QR codes para QR Code Jacking TCC",
        )

        @app.get("/", response_class=HTMLResponse)
        async def qr_generator_page(request: Request):
            """Página principal do gerador de QR codes."""
            return self.templates.TemplateResponse(
                "qr_generator.html",
                {
                    "request": request,
                    "server_url": f"http://{request.client.host}:{settings.server.port}",
                },
            )

        @app.post("/api/generate-qr")
        async def generate_qr_api(url: str, filename: str | None = None):
            """API para gerar QR code."""
            try:
                file_path, img_base64 = self.generate_qr_code(url, filename)

                return JSONResponse(
                    {
                        "status": "success",
                        "file_path": file_path,
                        "qr_code_base64": img_base64,
                        "url": url,
                    }
                )

            except Exception as e:
                logger.error(f"Erro na API de geração de QR: {e!s}")
                raise HTTPException(status_code=500, detail=str(e))

        @app.post("/api/generate-malicious-qr")
        async def generate_malicious_qr_api(
            server_url: str, device_id: str | None = None
        ):
            """API para gerar QR code malicioso."""
            try:
                file_path, img_base64 = self.generate_malicious_qr(
                    server_url, device_id
                )

                return JSONResponse(
                    {
                        "status": "success",
                        "file_path": file_path,
                        "qr_code_base64": img_base64,
                        "target_url": f"{server_url}/mobile-agent",
                    }
                )

            except Exception as e:
                logger.error(f"Erro na API de geração de QR malicioso: {e!s}")
                raise HTTPException(status_code=500, detail=str(e))

        @app.get("/api/qr-codes")
        async def list_qr_codes():
            """Lista todos os QR codes gerados."""
            try:
                qr_files = []
                for file_path in self.qr_codes_dir.glob("*.png"):
                    qr_files.append(
                        {
                            "filename": file_path.name,
                            "file_path": str(file_path),
                            "size": file_path.stat().st_size,
                            "created": file_path.stat().st_ctime,
                        }
                    )

                return JSONResponse({"status": "success", "qr_codes": qr_files})

            except Exception as e:
                logger.error(f"Erro ao listar QR codes: {e!s}")
                raise HTTPException(status_code=500, detail=str(e))

        @app.delete("/api/qr-codes/{filename}")
        async def delete_qr_code(filename: str):
            """Remove um QR code específico."""
            try:
                file_path = self.qr_codes_dir / filename

                if not file_path.exists():
                    raise HTTPException(
                        status_code=404, detail="QR code não encontrado"
                    )

                file_path.unlink()

                logger.info(f"QR code removido: {file_path}")

                return JSONResponse(
                    {
                        "status": "success",
                        "message": f"QR code {filename} removido com sucesso",
                    }
                )

            except Exception as e:
                logger.error(f"Erro ao remover QR code: {e!s}")
                raise HTTPException(status_code=500, detail=str(e))

        return app


# Instância global do gerador
qr_generator = QRCodeGenerator()
