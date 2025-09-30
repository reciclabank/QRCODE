# Sistema de Ataque Ético - QR Code Jacking
## TCC - Análise de Vulnerabilidades em QR Codes

### ⚠️ AVISO IMPORTANTE
Este sistema foi desenvolvido exclusivamente para fins educacionais e de pesquisa acadêmica. O uso deve ser restrito a:
- Testes éticos com consentimento explícito dos participantes
- Ambientes controlados e isolados
- Pesquisa acadêmica com supervisão adequada
- Demonstrações em sala de aula com autorização

---

## Visão Geral do Sistema

O sistema implementa um ataque ético de **QR Code Jacking** para demonstrar como códigos QR podem ser explorados para visualização remota de telas de dispositivos móveis. O objetivo é educar sobre vulnerabilidades e desenvolver contramedidas eficazes.

### Componentes Principais

1. **Sistema Atacante** (`attacker_system.ps1`)
   - Servidor HTTP para receber screenshots
   - Banco de dados SQLite para rastreamento
   - Túnel ngrok/SSH para comunicação
   - Interface de visualização em tempo real

2. **Agente Móvel** (`mobile_agent.html`)
      - Captura de screenshots via JavaScript
   - Envio automático de dados
   - Interface amigável para participantes

3. **Gerador de QR Code** (`qr_generator.ps1`)
   - Criação de QR codes maliciosos
   - Página HTML de apresentação
   - Integração com túnel

4. **Sistema de Configuração** (`setup.ps1`)
   - Instalação de dependências
   - Configuração do banco de dados
   - Testes do sistema

---

## Arquitetura do Sistema

```
┌─────────────────┐    ┌──────────────────┐    ┌─────────────────┐
│   Computador    │    │      Túnel       │    │   Dispositivos  │
│    Atacante     │◄──►│   (ngrok/SSH)    │◄──►│    Móveis       │
│                 │    │                  │    │                 │
│ ┌─────────────┐ │    │ ┌──────────────┐ │    │ ┌─────────────┐ │
│ │Servidor HTTP│ │    │ │   Público    │ │    │ │   Agente    │ │
│ │   :8080     │ │    │ │   Endpoint   │ │    │ │   HTML      │ │
│ └─────────────┘ │    │ └──────────────┘ │    │ └─────────────┘ │
│ ┌─────────────┐ │    │                  │    │ ┌─────────────┐ │
│ │   SQLite    │ │    │                  │    │ │ Screenshots │ │
│ │  Database   │ │    │                  │    │ │   Capture   │ │
│ └─────────────┘ │    │                  │    │ └─────────────┘ │
└─────────────────┘    └──────────────────┘    └─────────────────┘
```

---

## Fluxo de Ataque

### 1. Preparação
- Configuração do túnel (ngrok/SSH)
- Inicialização do servidor HTTP
- Criação do banco de dados
- Geração do QR code malicioso

### 2. Distribuição
- QR code compartilhado com participantes
- Participantes escaneiam voluntariamente

### 3. Infecção
- Agente HTML carregado no dispositivo
- Registro automático no banco de dados
- Início da captura de screenshots

### 4. Coleta
- Screenshots enviados a cada 2 segundos
- Dados armazenados no banco SQLite
- Visualização em tempo real no computador atacante

### 5. Análise
- Relatórios de atividade
- Estatísticas de dispositivos
- Análise de vulnerabilidades
- Captação de dados CPF,CNPJ,RG,LOGIN,SENHA,NUMEROS DE CARTÃO 
-URl pesquisadas 
-sites mais visitados 
-captação da geolocalização 
---

## Instalação e Configuração

### Pré-requisitos
- Windows 10/11
- PowerShell 7+
- SQLite3
- Ngrok (opcional)
- OpenSSH (opcional)

### Instalação Automática
```powershell
# Executar script de configuração
.\setup.ps1 -All
```

### Instalação Manual
```powershell
# 1. Instalar dependências
.\setup.ps1 -InstallDependencies

# 2. Configurar banco de dados
.\setup.ps1 -SetupDatabase

# 3. Testar sistema
.\setup.ps1 -TestSystem
```

---

## Uso do Sistema

### 1. Iniciar Sistema Atacante
```powershell
# Iniciar servidor e túnel
.\attacker_system.ps1 -Port 8080 -TunnelType ngrok
```

### 2. Gerar QR Code Malicioso
```powershell
# Gerar QR code para distribuição
.\qr_generator.ps1 -TunnelUrl "http://seu-tunnel.ngrok.io"
```

### 3. Monitorar Atividade
- Screenshots aparecem automaticamente
- Banco de dados registra todas as atividades
- Logs detalhados em `attack_log.txt`

---

## Estrutura do Banco de Dados

### Tabela: devices
```sql
CREATE TABLE devices (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    device_id TEXT UNIQUE NOT NULL,
    ip_address TEXT NOT NULL,
    user_agent TEXT,
    first_seen DATETIME DEFAULT CURRENT_TIMESTAMP,
    last_seen DATETIME DEFAULT CURRENT_TIMESTAMP,
    status TEXT DEFAULT 'active'
);
```

### Tabela: screenshots
```sql
CREATE TABLE screenshots (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    device_id TEXT NOT NULL,
    filename TEXT NOT NULL,
    timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
    file_size INTEGER,
    FOREIGN KEY (device_id) REFERENCES devices (device_id)
);
```

### Tabela: attack_log
```sql
CREATE TABLE attack_log (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
    event_type TEXT NOT NULL,
    device_id TEXT,
    message TEXT,
    status TEXT
);
```

---

## Configurações Avançadas

### Parâmetros do Sistema Atacante
```powershell
.\attacker_system.ps1 -Port 8080 -TunnelType ngrok -ScreenshotInterval 2 -DatabasePath ".\screenshots.db"
```

### Parâmetros do Gerador de QR
```powershell
.\qr_generator.ps1 -TunnelUrl "http://localhost:8080" -OutputFile "malicious_qr.html" -QRSize 300
```

---

## Monitoramento e Logs

### Logs do Sistema
- **attack_log.txt**: Log principal do sistema
- **screenshots/**: Pasta com todas as capturas
- **screenshots.db**: Banco de dados SQLite

### Comandos de Monitoramento
```powershell
# Ver dispositivos conectados
sqlite3 screenshots.db "SELECT * FROM devices;"

# Ver screenshots por dispositivo
sqlite3 screenshots.db "SELECT device_id, COUNT(*) as screenshots FROM screenshots GROUP BY device_id;"

# Ver log de atividades
Get-Content attack_log.txt -Tail 20
```

---

## Considerações de Segurança

### Medidas de Proteção
- Uso apenas em ambientes isolados
- Consentimento explícito dos participantes
- Dados criptografados em trânsito
- Logs detalhados para auditoria

### Limitações Técnicas
- Funciona apenas em navegadores web
- Não acessa dados nativos do sistema
- Screenshots simulados para demonstração
- Sem persistência após fechamento do navegador

---

## Análise de Vulnerabilidades

### Vulnerabilidades Demonstradas
1. **Confiança Excessiva em QR Codes**
   - Usuários escaneiam sem verificação
   - Falta de validação de origem

2. **Ausência de Verificação de Integridade**
   - QR codes podem ser facilmente clonados
   - Sem assinatura digital

3. **Engenharia Social**
   - Aparência legítima de códigos
   - Uso de termos acadêmicos para ganhar confiança

4. **Falta de Controles de Segurança**
   - Navegadores não verificam conteúdo
   - Ausência de sandboxing adequado

### Contramedidas Propostas
1. **Validação de Origem**
   - Verificação de certificados digitais
   - Assinatura criptográfica de QR codes

2. **Educação do Usuário**
   - Conscientização sobre riscos
   - Treinamento em segurança

3. **Controles Técnicos**
   - Sandboxing de conteúdo web
   - Verificação de integridade

4. **Monitoramento**
   - Detecção de atividades suspeitas
   - Alertas de segurança

---

## Relatórios e Análises

### Relatório de Atividade
```powershell
# Gerar relatório completo
sqlite3 screenshots.db "
SELECT 
    d.device_id,
    d.ip_address,
    d.first_seen,
    d.last_seen,
    COUNT(s.id) as total_screenshots,
    MAX(s.timestamp) as last_screenshot
FROM devices d
LEFT JOIN screenshots s ON d.device_id = s.device_id
GROUP BY d.device_id
ORDER BY d.first_seen;
"
```

### Estatísticas do Ataque
- Total de dispositivos comprometidos
- Número de screenshots coletados
- Duração média das sessões
- Taxa de sucesso do ataque

---

## Aspectos Éticos e Legais

### Considerações Éticas
- Consentimento livre e esclarecido
- Uso apenas para fins educacionais
- Proteção da privacidade dos participantes
- Transparência sobre coleta de dados

### Aspectos Legais
- Conformidade com LGPD/GDPR
- Autorização institucional
- Supervisão acadêmica adequada
- Documentação completa do processo

### Termo de Consentimento
- Objetivo claro da pesquisa
- Procedimentos detalhados
- Riscos e benefícios explicados
- Direitos do participante
- Confidencialidade garantida

---

## Troubleshooting

### Problemas Comuns

#### 1. Túnel não conecta
```powershell
# Verificar se ngrok está rodando
ngrok version

# Reiniciar túnel
ngrok http 8080
```

#### 2. Banco de dados não inicializa
```powershell
# Verificar SQLite
sqlite3 --version

# Recriar banco
Remove-Item screenshots.db -Force
.\setup.ps1 -SetupDatabase
```

#### 3. Screenshots não aparecem
```powershell
# Verificar servidor HTTP
netstat -an | findstr :8080

# Verificar logs
Get-Content attack_log.txt -Tail 10
```

#### 4. QR code não funciona
```powershell
# Verificar URL do túnel
# Testar conectividade
Test-NetConnection -ComputerName localhost -Port 8080
```

---

## Desenvolvimento e Extensões

### Possíveis Melhorias
1. **Interface Gráfica**
   - Dashboard web para monitoramento
   - Visualização em tempo real
   - Gráficos e estatísticas

2. **Análise Avançada**
   - OCR em screenshots
   - Detecção de atividades suspeitas
   - Machine learning para classificação

3. **Contramedidas**
   - Sistema de detecção
   - Bloqueio automático
   - Alertas de segurança

4. **Integração**
   - APIs para outros sistemas
   - Exportação de dados
   - Relatórios automatizados

---

## Conclusão

Este sistema demonstra efetivamente as vulnerabilidades associadas ao QR Code Jacking, fornecendo uma base sólida para:

1. **Educação em Segurança**
   - Conscientização sobre riscos
   - Treinamento prático
   - Desenvolvimento de habilidades

2. **Pesquisa Acadêmica**
   - Análise de vulnerabilidades
   - Desenvolvimento de contramedidas
   - Contribuição para o conhecimento

3. **Desenvolvimento de Defesas**
   - Identificação de pontos fracos
   - Implementação de proteções
   - Validação de soluções

O uso responsável e ético deste sistema é fundamental para garantir que contribua positivamente para a segurança cibernética e a educação em segurança.

---

**Autor**: [Seu Nome]  
**Orientador**: [Nome do Orientador]  
**Instituição**: [Nome da Instituição]  
**Ano**: 2025  
**Versão**: 1.0
