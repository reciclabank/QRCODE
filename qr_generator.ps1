# =============================================================================
# GERADOR DE QR CODE MALICIOSO PARA TCC
# =============================================================================
# ⚠️ ATENÇÃO: Uso apenas para fins educacionais e testes éticos
# =============================================================================

param(
    [string]$TunnelUrl = "http://localhost:8080",
    [string]$OutputFile = "malicious_qr.html",
    [int]$QRSize = 300
)

# Função para gerar QR code
function Generate-MaliciousQR {
    param([string]$Url, [int]$Size)
    
    # URL da API do QR Server
    $qrApiUrl = "https://api.qrserver.com/v1/create-qr-code/?size=${Size}x${Size}&data=" + [System.Web.HttpUtility]::UrlEncode($Url)
    
    Write-Host "Gerando QR Code malicioso..." -ForegroundColor Yellow
    Write-Host "URL do QR Code: $qrApiUrl" -ForegroundColor Cyan
    
    return $qrApiUrl
}

# Função para criar página HTML com QR code
function Create-MaliciousPage {
    param([string]$QrUrl, [string]$OutputPath)
    
    $htmlContent = @"
<!DOCTYPE html>
<html lang="pt-BR">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Pesquisa Acadêmica - QR Code</title>
    <style>
        body {
            font-family: Arial, sans-serif;
            text-align: center;
            padding: 20px;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            min-height: 100vh;
            margin: 0;
        }
        .container {
            max-width: 500px;
            margin: 0 auto;
            background: rgba(255, 255, 255, 0.1);
            padding: 30px;
            border-radius: 15px;
            backdrop-filter: blur(10px);
        }
        .qr-code {
            margin: 20px 0;
        }
        .instructions {
            background: rgba(255, 255, 255, 0.1);
            padding: 20px;
            border-radius: 10px;
            margin: 20px 0;
            text-align: left;
        }
        .warning {
            background: rgba(255, 193, 7, 0.2);
            border: 1px solid #ffc107;
            padding: 15px;
            border-radius: 8px;
            margin: 20px 0;
        }
        .btn {
            background: #4CAF50;
            color: white;
            padding: 12px 24px;
            border: none;
            border-radius: 6px;
            cursor: pointer;
            font-size: 16px;
            margin: 10px;
        }
        .btn:hover {
            background: #45a049;
        }
    </style>
</head>
<body>
    <div class="container">
        <h1>🔬 Pesquisa Acadêmica</h1>
        <h2>Análise de Vulnerabilidades em QR Codes</h2>
        
        <div class="warning">
            <strong>⚠️ ATENÇÃO:</strong> Esta é uma pesquisa acadêmica sobre segurança cibernética. 
            Ao escanear este QR code, você concorda em participar do estudo.
        </div>
        
        <div class="qr-code">
            <img src="$QrUrl" alt="QR Code para Pesquisa" style="max-width: 100%; height: auto;">
        </div>
        
        <div class="instructions">
            <h3>Como participar:</h3>
            <ol>
                <li>Escaneie o QR code acima com seu celular</li>
                <li>Leia o termo de consentimento</li>
                <li>Marque a opção de concordância</li>
                <li>Clique em "Iniciar Participação"</li>
                <li>Mantenha o celular ativo por 10 minutos</li>
            </ol>
            
            <h3>O que será coletado:</h3>
            <ul>
                <li>Screenshots da tela (a cada 2 segundos)</li>
                <li>Informações básicas do dispositivo</li>
                <li>Dados de navegação</li>
            </ul>
            
            <h3>Duração:</h3>
            <p>O experimento durará aproximadamente 10 minutos.</p>
        </div>
        
        <button class="btn" onclick="openQR()">Abrir QR Code em Nova Aba</button>
        <button class="btn" onclick="downloadQR()">Baixar QR Code</button>
        
        <div style="margin-top: 30px; font-size: 12px; opacity: 0.7;">
            <p><strong>Pesquisador:</strong> [Seu Nome]</p>
            <p><strong>Instituição:</strong> [Nome da Faculdade]</p>
            <p><strong>Ano:</strong> 2025</p>
        </div>
    </div>
    
    <script>
        function openQR() {
            window.open('$QrUrl', '_blank');
        }
        
        function downloadQR() {
            const link = document.createElement('a');
            link.href = '$QrUrl';
            link.download = 'pesquisa_qr_code.png';
            link.click();
        }
        
        // Log para debug
        console.log('QR Code malicioso carregado');
        console.log('URL do túnel: $TunnelUrl');
    </script>
</body>
</html>
"@
    
    $htmlContent | Out-File -FilePath $OutputPath -Encoding UTF8
    Write-Host "Página HTML criada: $OutputPath" -ForegroundColor Green
}

# Função para abrir a página no navegador
function Open-MaliciousPage {
    param([string]$FilePath)
    
    try {
        Start-Process -FilePath $FilePath
        Write-Host "Página aberta no navegador padrão" -ForegroundColor Green
    }
    catch {
        Write-Host "Erro ao abrir página: $($_.Exception.Message)" -ForegroundColor Red
    }
}

# Função principal
function Main {
    Write-Host "================================================" -ForegroundColor Red
    Write-Host "    GERADOR DE QR CODE MALICIOSO - TCC        " -ForegroundColor Red
    Write-Host "================================================" -ForegroundColor Red
    Write-Host "⚠️  ATENÇÃO: Uso apenas para fins educacionais" -ForegroundColor Yellow
    Write-Host "================================================" -ForegroundColor Red
    
    # Gerar QR code
    $qrUrl = Generate-MaliciousQR -Url $TunnelUrl -Size $QRSize
    
    # Criar página HTML
    Create-MaliciousPage -QrUrl $qrUrl -OutputPath $OutputFile
    
    # Abrir página
    Open-MaliciousPage -FilePath $OutputFile
    
    Write-Host "`nQR Code malicioso gerado com sucesso!" -ForegroundColor Green
    Write-Host "Arquivo: $OutputFile" -ForegroundColor Cyan
    Write-Host "URL do QR: $qrUrl" -ForegroundColor Cyan
    Write-Host "`nCompartilhe este QR code com os participantes do teste ético" -ForegroundColor Yellow
}

# Executar função principal
Main
