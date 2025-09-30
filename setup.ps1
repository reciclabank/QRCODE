# =============================================================================
# SCRIPT DE CONFIGURAÇÃO DO SISTEMA DE ATAQUE ÉTICO
# TCC - QR Code Jacking como Vetor de Ataque
# =============================================================================
# ⚠️ ATENÇÃO: Uso apenas para fins educacionais e testes éticos
# =============================================================================

param(
    [switch]$InstallDependencies,
    [switch]$SetupDatabase,
    [switch]$TestSystem,
    [switch]$All
)

# Função para verificar se um comando existe
function Test-Command {
    param([string]$Command)
    try {
        Get-Command $Command -ErrorAction Stop | Out-Null
        return $true
    }
    catch {
        return $false
    }
}

# Função para instalar dependências
function Install-Dependencies {
    Write-Host "Instalando dependências do sistema..." -ForegroundColor Yellow
    
    # Verificar PowerShell
    if ($PSVersionTable.PSVersion.Major -lt 7) {
        Write-Host "Instalando PowerShell 7..." -ForegroundColor Yellow
        try {
            winget install Microsoft.PowerShell
            Write-Host "PowerShell 7 instalado com sucesso" -ForegroundColor Green
        }
        catch {
            Write-Host "Erro ao instalar PowerShell 7: $($_.Exception.Message)" -ForegroundColor Red
        }
    }
    
    # Verificar SQLite
    if (!(Test-Command "sqlite3")) {
        Write-Host "Instalando SQLite..." -ForegroundColor Yellow
        try {
            winget install SQLite.SQLite
            Write-Host "SQLite instalado com sucesso" -ForegroundColor Green
        }
        catch {
            Write-Host "Erro ao instalar SQLite: $($_.Exception.Message)" -ForegroundColor Red
        }
    }
    
    # Verificar Ngrok
    if (!(Test-Command "ngrok")) {
        Write-Host "Instalando Ngrok..." -ForegroundColor Yellow
        try {
            winget install ngrok.ngrok
            Write-Host "Ngrok instalado com sucesso" -ForegroundColor Green
        }
        catch {
            Write-Host "Erro ao instalar Ngrok: $($_.Exception.Message)" -ForegroundColor Red
        }
    }
    
    # Verificar OpenSSH
    if (!(Test-Command "ssh")) {
        Write-Host "Instalando OpenSSH..." -ForegroundColor Yellow
        try {
            Add-WindowsCapability -Online -Name OpenSSH.Client~~~~0.0.1.0
            Add-WindowsCapability -Online -Name OpenSSH.Server~~~~0.0.1.0
            Write-Host "OpenSSH instalado com sucesso" -ForegroundColor Green
        }
        catch {
            Write-Host "Erro ao instalar OpenSSH: $($_.Exception.Message)" -ForegroundColor Red
        }
    }
    
    Write-Host "Instalação de dependências concluída!" -ForegroundColor Green
}

# Função para configurar banco de dados
function Setup-Database {
    Write-Host "Configurando banco de dados..." -ForegroundColor Yellow
    
    # Criar diretórios necessários
    $directories = @("screenshots", "logs", "data")
    foreach ($dir in $directories) {
        if (!(Test-Path $dir)) {
            New-Item -ItemType Directory -Path $dir -Force | Out-Null
            Write-Host "Diretório criado: $dir" -ForegroundColor Green
        }
    }
    
    # Criar banco de dados SQLite
    $dbPath = ".\screenshots.db"
    if (Test-Command "sqlite3") {
        $createTablesSQL = @"
CREATE TABLE IF NOT EXISTS devices (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    device_id TEXT UNIQUE NOT NULL,
    ip_address TEXT NOT NULL,
    user_agent TEXT,
    first_seen DATETIME DEFAULT CURRENT_TIMESTAMP,
    last_seen DATETIME DEFAULT CURRENT_TIMESTAMP,
    status TEXT DEFAULT 'active'
);

CREATE TABLE IF NOT EXISTS screenshots (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    device_id TEXT NOT NULL,
    filename TEXT NOT NULL,
    timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
    file_size INTEGER,
    FOREIGN KEY (device_id) REFERENCES devices (device_id)
);

CREATE TABLE IF NOT EXISTS attack_log (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
    event_type TEXT NOT NULL,
    device_id TEXT,
    message TEXT,
    status TEXT
);
"@
        
        try {
            $createTablesSQL | sqlite3 $dbPath
            Write-Host "Banco de dados configurado: $dbPath" -ForegroundColor Green
        }
        catch {
            Write-Host "Erro ao configurar banco de dados: $($_.Exception.Message)" -ForegroundColor Red
        }
    }
    else {
        Write-Host "SQLite não encontrado. Instale primeiro." -ForegroundColor Red
    }
}

# Função para testar o sistema
function Test-System {
    Write-Host "Testando sistema..." -ForegroundColor Yellow
    
    $tests = @(
        @{Name="PowerShell"; Command="pwsh --version"; Required=$true},
        @{Name="SQLite"; Command="sqlite3 --version"; Required=$true},
        @{Name="Ngrok"; Command="ngrok version"; Required=$false},
        @{Name="OpenSSH"; Command="ssh -V"; Required=$false}
    )
    
    $allPassed = $true
    
    foreach ($test in $tests) {
        Write-Host "Testando $($test.Name)..." -NoNewline
        if (Test-Command $test.Command.Split(' ')[0]) {
            Write-Host " ✓" -ForegroundColor Green
        }
        else {
            Write-Host " ✗" -ForegroundColor Red
            if ($test.Required) {
                $allPassed = $false
            }
        }
    }
    
    # Testar arquivos do projeto
    $requiredFiles = @("attacker_system.ps1", "mobile_agent.html", "qr_generator.ps1")
    foreach ($file in $requiredFiles) {
        Write-Host "Verificando arquivo $file..." -NoNewline
        if (Test-Path $file) {
            Write-Host " ✓" -ForegroundColor Green
        }
        else {
            Write-Host " ✗" -ForegroundColor Red
            $allPassed = $false
        }
    }
    
    if ($allPassed) {
        Write-Host "`nTodos os testes passaram! Sistema pronto para uso." -ForegroundColor Green
    }
    else {
        Write-Host "`nAlguns testes falharam. Verifique as dependências." -ForegroundColor Red
    }
}

# Função para criar arquivo de configuração
function Create-ConfigFile {
    $config = @{
        Port = 8080
        TunnelType = "ngrok"
        ScreenshotInterval = 2
        DatabasePath = ".\screenshots.db"
        ScreenshotFolder = ".\screenshots"
        LogFile = ".\logs\attack.log"
        MaxScreenshots = 300
        QRSize = 300
    }
    
    $config | ConvertTo-Json | Out-File -FilePath "config.json" -Encoding UTF8
    Write-Host "Arquivo de configuração criado: config.json" -ForegroundColor Green
}

# Função para criar termo de consentimento
function Create-ConsentForm {
    $consentForm = @"
TERMO DE CONSENTIMENTO LIVRE E ESCLARECIDO

Pesquisa: Análise de Vulnerabilidades em QR Codes como Vetor de Ataque Cibernético

Pesquisador: [Seu Nome]
Instituição: [Nome da Faculdade]
Orientador: [Nome do Orientador]

OBJETIVO DA PESQUISA:
Esta pesquisa tem como objetivo estudar vulnerabilidades em códigos QR e seus impactos na segurança cibernética, visando o desenvolvimento de contramedidas eficazes para proteger usuários contra ataques de QR Code Jacking.

PROCEDIMENTOS:
- Você será solicitado a escanear um código QR
- O sistema coletará screenshots da tela do seu dispositivo
- Dados básicos do dispositivo serão registrados
- A coleta durará aproximadamente 10 minutos

DADOS COLETADOS:
- Screenshots da tela (a cada 2 segundos)
- Informações básicas do dispositivo (ID, IP, navegador)
- Dados de navegação e interação
- Timestamps das atividades

CONFIDENCIALIDADE:
Todos os dados coletados serão utilizados exclusivamente para fins acadêmicos e serão mantidos em sigilo absoluto. Nenhuma informação pessoal será divulgada.

RISCOS E BENEFÍCIOS:
- Riscos: Mínimos, limitados ao uso temporário de recursos do dispositivo
- Benefícios: Contribuição para o avanço do conhecimento em segurança cibernética

DIREITOS DO PARTICIPANTE:
- Você pode interromper sua participação a qualquer momento
- Você pode solicitar a exclusão de seus dados
- Você pode solicitar informações sobre o uso dos dados

CONSENTIMENTO:
Ao marcar a opção de concordância e iniciar a participação, você declara ter lido, compreendido e concordado com os termos acima.

Data: _______________    Assinatura: _______________

Nome: _______________    CPF: _______________
"@
    
    $consentForm | Out-File -FilePath "termo_consentimento.txt" -Encoding UTF8
    Write-Host "Termo de consentimento criado: termo_consentimento.txt" -ForegroundColor Green
}

# Função principal
function Main {
    Write-Host "================================================" -ForegroundColor Red
    Write-Host "    CONFIGURAÇÃO DO SISTEMA DE ATAQUE ÉTICO   " -ForegroundColor Red
    Write-Host "================================================" -ForegroundColor Red
    Write-Host "⚠️  ATENÇÃO: Uso apenas para fins educacionais" -ForegroundColor Yellow
    Write-Host "================================================" -ForegroundColor Red
    
    if ($InstallDependencies -or $All) {
        Install-Dependencies
    }
    
    if ($SetupDatabase -or $All) {
        Setup-Database
    }
    
    if ($TestSystem -or $All) {
        Test-System
    }
    
    # Sempre criar arquivos de configuração
    Create-ConfigFile
    Create-ConsentForm
    
    Write-Host "`nConfiguração concluída!" -ForegroundColor Green
    Write-Host "Para iniciar o sistema, execute: .\attacker_system.ps1" -ForegroundColor Cyan
    Write-Host "Para gerar QR code, execute: .\qr_generator.ps1" -ForegroundColor Cyan
}

# Executar função principal
Main
