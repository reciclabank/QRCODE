"""
Configurações do sistema QR Code Jacking TCC
============================================

Gerencia todas as configurações do sistema usando Pydantic Settings.
"""

from pathlib import Path

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class DatabaseSettings(BaseSettings):
    """Configurações do banco de dados PostgreSQL."""

    url: str = Field(
        default="postgresql://postgres:password@localhost:5432/qr_jacking_db"
    )
    host: str = Field(default="localhost")
    port: int = Field(default=5432)
    name: str = Field(default="qr_jacking_db")
    user: str = Field(default="postgres")
    password: str = Field(default="password")
    echo: bool = Field(default=False)

    model_config = SettingsConfigDict(env_prefix="DATABASE_")


class ServerSettings(BaseSettings):
    """Configurações do servidor FastAPI."""

    host: str = Field(default="0.0.0.0")
    port: int = Field(default=8080)
    reload: bool = Field(default=True)
    debug: bool = Field(default=True)

    model_config = SettingsConfigDict(env_prefix="SERVER_")


class SecuritySettings(BaseSettings):
    """Configurações de segurança."""

    secret_key: str = Field(default="your-secret-key-here-change-in-production")
    jwt_secret_key: str = Field(default="your-jwt-secret-key-here")
    jwt_algorithm: str = Field(default="HS256")
    jwt_expiration_hours: int = Field(default=24)

    model_config = SettingsConfigDict(env_prefix="SECURITY_")


class QRCodeSettings(BaseSettings):
    """Configurações de geração de QR Code."""

    size: int = Field(default=10)
    border: int = Field(default=4)
    error_correction: str = Field(default="M")

    model_config = SettingsConfigDict(env_prefix="QR_CODE_")


class ScreenshotSettings(BaseSettings):
    """Configurações de captura de tela."""

    interval: int = Field(default=2)
    quality: int = Field(default=85)
    format: str = Field(default="PNG")

    model_config = SettingsConfigDict(env_prefix="SCREENSHOT_")


class TunnelSettings(BaseSettings):
    """Configurações de túnel."""

    ngrok_authtoken: str | None = Field(default=None)
    tunnel_type: str = Field(default="ngrok")
    tunnel_port: int = Field(default=8080)

    model_config = SettingsConfigDict(env_prefix="TUNNEL_")


class MCPSettings(BaseSettings):
    """Configurações do MCP (Model Context Protocol)."""

    postgres_enabled: bool = Field(default=True)
    sequential_thinking_enabled: bool = Field(default=True)

    model_config = SettingsConfigDict(env_prefix="MCP_")


class LoggingSettings(BaseSettings):
    """Configurações de logging."""

    level: str = Field(default="INFO")
    file: str = Field(default="logs/app.log")
    max_size: str = Field(default="10MB")
    backup_count: int = Field(default=5)

    model_config = SettingsConfigDict(env_prefix="LOG_")


class DevelopmentSettings(BaseSettings):
    """Configurações de desenvolvimento."""

    ruff_enabled: bool = Field(default=True)
    black_enabled: bool = Field(default=True)
    mypy_enabled: bool = Field(default=True)
    test_coverage_threshold: int = Field(default=75)

    model_config = SettingsConfigDict(env_prefix="DEV_")


class EthicalHackingSettings(BaseSettings):
    """Configurações específicas para hacking ético."""

    consent_required: bool = Field(default=True)
    term_of_consent_file: str = Field(default="termo_consentimento.txt")
    max_connected_devices: int = Field(default=10)
    session_timeout_minutes: int = Field(default=60)

    model_config = SettingsConfigDict(env_prefix="ETHICAL_")


class Settings(BaseSettings):
    """Configurações principais do sistema."""

    app_name: str = Field(default="QR Code Jacking TCC")
    app_version: str = Field(default="1.0.0")

    database: DatabaseSettings = Field(default_factory=DatabaseSettings)
    server: ServerSettings = Field(default_factory=ServerSettings)
    security: SecuritySettings = Field(default_factory=SecuritySettings)
    qr_code: QRCodeSettings = Field(default_factory=QRCodeSettings)
    screenshot: ScreenshotSettings = Field(default_factory=ScreenshotSettings)
    tunnel: TunnelSettings = Field(default_factory=TunnelSettings)
    mcp: MCPSettings = Field(default_factory=MCPSettings)
    logging: LoggingSettings = Field(default_factory=LoggingSettings)
    development: DevelopmentSettings = Field(default_factory=DevelopmentSettings)
    ethical: EthicalHackingSettings = Field(default_factory=EthicalHackingSettings)

    model_config = SettingsConfigDict(
        env_file=".env", env_file_encoding="utf-8", case_sensitive=False, extra="ignore"
    )

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        # Criar diretórios necessários
        self._create_directories()

    def _create_directories(self) -> None:
        """Cria diretórios necessários para o funcionamento do sistema."""
        directories = [
            "logs",
            "screenshots",
            "data",
            "static",
            "templates",
            "migrations",
        ]

        for directory in directories:
            Path(directory).mkdir(exist_ok=True)


# Instância global das configurações
settings = Settings()
