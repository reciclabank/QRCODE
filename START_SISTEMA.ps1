# =============================================================================
# SCRIPT DE INICIALIZAÇÃO - QR CODE JACKING TCC PYTHON
# =============================================================================
# Ativa o ambiente virtual e inicia o sistema completo
# =============================================================================

param(
    [switch]$WithNgrok,
    [int]$Port = 8080
)

Write-Host "=== INICIANDO SISTEMA QR CODE JACKING TCC ===" -ForegroundColor Cyan
Write-Host ""

# Verificar se está no diretório correto
$projectPath = "C:\Users\italo\Desktop\Codigos\gemini_cli_project\QRCODE"
if ($PWD.Path -ne $projectPath) {
    Write-Host "[INFO] Navegando para diretório do projeto..." -ForegroundColor Yellow
    Set-Location $projectPath
}

# Verificar se venv existe
if (!(Test-Path "venv")) {
    Write-Host "[ERRO] Ambiente virtual não encontrado!" -ForegroundColor Red
    Write-Host "[INFO] Execute: python -m venv venv" -ForegroundColor Yellow
    exit 1
}

Write-Host "[OK] Diretório do projeto: $projectPath" -ForegroundColor Green
Write-Host "[OK] Ambiente virtual encontrado: venv\" -ForegroundColor Green
Write-Host ""

# Ativar ambiente virtual
Write-Host "[INFO] Ativando ambiente virtual Python..." -ForegroundColor Yellow
& ".\venv\Scripts\Activate.ps1"

# Verificar ativação
$venvPath = $env:VIRTUAL_ENV
if ($venvPath) {
    Write-Host "[OK] Ambiente virtual ativo: $venvPath" -ForegroundColor Green
} else {
    Write-Host "[AVISO] Ambiente virtual pode não estar ativo" -ForegroundColor Yellow
}

Write-Host ""

# Verificar Python
Write-Host "[INFO] Verificando Python..." -ForegroundColor Yellow
$pythonVersion = python --version
Write-Host "[OK] $pythonVersion" -ForegroundColor Green
Write-Host ""

# Verificar dependências críticas
Write-Host "[INFO] Verificando dependências críticas..." -ForegroundColor Yellow
$packages = @("fastapi", "uvicorn", "sqlalchemy", "ruff", "loguru")
foreach ($package in $packages) {
    $installed = pip show $package 2>&1 | Select-String "Name:"
    if ($installed) {
        Write-Host "[OK] $package instalado" -ForegroundColor Green
    } else {
        Write-Host "[ERRO] $package NÃO instalado" -ForegroundColor Red
    }
}
Write-Host ""

# Iniciar ngrok se solicitado
if ($WithNgrok) {
    Write-Host "[INFO] Iniciando túnel ngrok..." -ForegroundColor Yellow
    Start-Process -FilePath "ngrok" -ArgumentList "http", $Port -WindowStyle Normal
    Write-Host "[OK] Ngrok iniciado em outra janela" -ForegroundColor Green
    Write-Host "[INFO] Aguardando túnel inicializar..." -ForegroundColor Yellow
    Start-Sleep -Seconds 5
    Write-Host ""
}

# Exibir informações do sistema
Write-Host "=== INFORMAÇÕES DO SISTEMA ===" -ForegroundColor Cyan
Write-Host "Diretório: $projectPath"
Write-Host "Ambiente Virtual: venv\"
Write-Host "Python: $pythonVersion"
Write-Host "Porta: $Port"
Write-Host "Ngrok: $(if($WithNgrok){'Ativo'}else{'Desativado'})"
Write-Host ""

# Instruções
Write-Host "=== INSTRUÇÕES ===" -ForegroundColor Cyan
Write-Host "1. Dashboard: http://localhost:$Port" -ForegroundColor White
Write-Host "2. Mobile Agent: http://localhost:$Port/mobile-agent" -ForegroundColor White
Write-Host "3. API Stats: http://localhost:$Port/api/stats" -ForegroundColor White
if ($WithNgrok) {
    Write-Host "4. URL Ngrok: Verifique a janela do ngrok" -ForegroundColor White
}
Write-Host ""
Write-Host "Pressione Ctrl+C para parar o servidor" -ForegroundColor Yellow
Write-Host ""
Write-Host "=== INICIANDO SERVIDOR FASTAPI ===" -ForegroundColor Cyan
Write-Host ""

# Iniciar servidor
python main.py
