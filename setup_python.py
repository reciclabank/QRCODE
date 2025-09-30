"""
Script de Configuração Python - QR Code Jacking TCC
==================================================

Configura o ambiente Python e instala dependências.
"""

import os
import subprocess
import sys
from pathlib import Path


def run_command(command: str, description: str) -> bool:
    """Executa um comando e retorna True se bem-sucedido."""
    print(f"[INFO] {description}...")
    try:
        result = subprocess.run(
            command, shell=True, check=True, capture_output=True, text=True
        )
        print(f"[OK] {description} - Sucesso")
        return True
    except subprocess.CalledProcessError as e:
        print(f"[ERRO] {description} - Erro: {e.stderr}")
        return False


def check_python_version() -> bool:
    """Verifica se a versão do Python é compatível."""
    version = sys.version_info
    if version.major < 3 or (version.major == 3 and version.minor < 11):
        print(
            f"[ERRO] Python {version.major}.{version.minor} nao e compativel. Necessario Python 3.11+"
        )
        return False

    print(f"[OK] Python {version.major}.{version.minor}.{version.micro} - Compativel")
    return True


def create_directories():
    """Cria diretórios necessários."""
    directories = [
        "logs",
        "screenshots",
        "data",
        "static",
        "templates",
        "migrations",
        "qr_codes",
    ]

    for directory in directories:
        Path(directory).mkdir(exist_ok=True)
        print(f"[OK] Diretorio criado: {directory}")


def install_dependencies():
    """Instala dependências Python."""
    print("[INFO] Instalando dependencias Python...")

    # Atualizar pip
    if not run_command("python -m pip install --upgrade pip", "Atualizando pip"):
        return False

    # Instalar dependências
    if not run_command("pip install -r requirements.txt", "Instalando dependencias"):
        return False

    return True


def setup_ruff():
    """Configura Ruff para diagnóstico e manutenção."""
    print("[INFO] Configurando Ruff...")

    # Verificar se Ruff está instalado
    if not run_command("ruff --version", "Verificando Ruff"):
        print("[INFO] Ruff nao encontrado. Instalando...")
        if not run_command("pip install ruff", "Instalando Ruff"):
            return False

    # Executar diagnóstico
    print("[INFO] Executando diagnostico com Ruff...")
    run_command("ruff check .", "Diagnostico Ruff")

    # Formatar código
    print("[INFO] Formatando codigo com Ruff...")
    run_command("ruff format .", "Formatacao Ruff")

    return True


def setup_database():
    """Configura banco de dados PostgreSQL."""
    print("[INFO] Configurando banco de dados...")

    # Verificar se PostgreSQL está disponível
    try:
        import psycopg2

        print("[OK] psycopg2 disponivel")
    except ImportError:
        print("[INFO] psycopg2 nao encontrado. Instalando...")
        if not run_command("pip install psycopg2-binary", "Instalando psycopg2"):
            return False

    # Criar arquivo .env se não existir
    env_file = Path(".env")
    if not env_file.exists():
        env_example = Path(".env.example")
        if env_example.exists():
            env_file.write_text(env_example.read_text())
            print("[OK] Arquivo .env criado a partir do .env.example")
        else:
            print("[AVISO] Arquivo .env.example nao encontrado")

    return True


def run_tests():
    """Executa testes do sistema."""
    print("[INFO] Executando testes...")

    # Verificar se pytest está disponível
    try:
        import pytest

        print("[OK] pytest disponivel")
    except ImportError:
        print("[INFO] pytest nao encontrado. Instalando...")
        if not run_command("pip install pytest pytest-cov", "Instalando pytest"):
            return False

    # Executar testes
    run_command("pytest tests/ -v", "Executando testes")

    return True


def main():
    """Função principal de configuração."""
    print("=== CONFIGURACAO PYTHON - QR CODE JACKING TCC ===")
    print()

    # Verificar versão do Python
    if not check_python_version():
        sys.exit(1)

    # Criar diretórios
    print("Criando diretorios...")
    create_directories()
    print()

    # Instalar dependências
    if not install_dependencies():
        print("Falha na instalacao de dependencias")
        sys.exit(1)
    print()

    # Configurar Ruff
    if not setup_ruff():
        print("Falha na configuracao do Ruff")
        sys.exit(1)
    print()

    # Configurar banco de dados
    if not setup_database():
        print("Falha na configuracao do banco de dados")
        sys.exit(1)
    print()

    # Executar testes
    run_tests()
    print()

    print("=== CONFIGURACAO CONCLUIDA COM SUCESSO ===")
    print()
    print("Proximos passos:")
    print("1. Configure o arquivo .env com suas credenciais")
    print("2. Execute: python main.py")
    print("3. Acesse: http://localhost:8080")
    print("4. Gere QR codes em: http://localhost:8080/qr-generator")
    print()
    print("Comandos uteis:")
    print("- Ruff check: ruff check .")
    print("- Ruff format: ruff format .")
    print("- Executar testes: pytest tests/ -v")
    print("- Iniciar servidor: python main.py")


if __name__ == "__main__":
    main()
