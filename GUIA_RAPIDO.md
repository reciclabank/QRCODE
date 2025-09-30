# 🚀 Guia Rápido - Sistema QR Code Jacking TCC Python

## ✅ Status Atual

### **Ambiente Virtual**
- ✅ **Localização**: `C:\Users\italo\Desktop\Codigos\gemini_cli_project\QRCODE\venv\`
- ✅ **Python**: 3.13.4
- ✅ **Status**: Ativo e funcional
- ✅ **Dependências**: Todas instaladas

### **Servidor FastAPI**
- ✅ **Rodando**: http://localhost:8080
- ✅ **Database**: SQLite (screenshots.db)
- ✅ **Ruff**: 100% sem erros

### **MCPs Configurados no Cursor**
- ✅ **PostgreSQL Server**: Conectado ao Supabase
- ✅ **Sequential Thinking**: Configurado

---

## 🎯 Como Usar (3 Passos)

### **Opção 1: Script Automatizado** (RECOMENDADO)

```powershell
# Sem ngrok (só localhost)
.\START_SISTEMA.ps1

# Com ngrok (acesso externo)
.\START_SISTEMA.ps1 -WithNgrok
```

### **Opção 2: Manual**

```powershell
# 1. Ir para o projeto
cd "C:\Users\italo\Desktop\Codigos\gemini_cli_project\QRCODE"

# 2. Ativar venv
.\venv\Scripts\Activate.ps1

# 3. Iniciar servidor
python main.py
```

---

## 🌐 URLs Importantes

| Descrição | URL |
|-----------|-----|
| **Dashboard Principal** | http://localhost:8080 |
| **Agente Móvel** | http://localhost:8080/mobile-agent |
| **Estatísticas API** | http://localhost:8080/api/stats |
| **Dispositivos** | http://localhost:8080/api/devices |

---

## 🔧 MCPs no Cursor

### **Como Verificar**
1. Abrir: **Cursor Settings** (Ctrl+,)
2. Ir em: **Tools** (menu lateral)
3. Verificar: **Installed MCP Servers**

### **MCPs Disponíveis**
✅ **postgres** (6 tools enabled)  
✅ **sequential-thinking**

### **Arquivo de Configuração**
```
C:\Users\italo\.cursor\mcp.json
```

### **Conteúdo**
```json
{
  "mcpServers": {
    "postgres": {
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-postgres"],
      "env": {
        "POSTGRES_CONNECTION_STRING": "postgresql://postgres:..."
      }
    },
    "sequential-thinking": {
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-sequential-thinking"]
    }
  }
}
```

**⚠️ Se não aparecerem, REINICIE o Cursor completamente!**

---

## 🔥 Ngrok - Acesso Externo

### **Authtoken Configurado**
```
33NqYmLDQuWvLLfSUxL6z5NLXEy_49A7agLAzKf6GKZx8gMTC
```

### **Iniciar Túnel**

```powershell
# Manualmente
ngrok http 8080

# Automaticamente
.\START_SISTEMA.ps1 -WithNgrok
```

### **Obter URL Pública**
1. Após iniciar ngrok, veja a saída
2. Copie a URL `https://XXXX-XXX-XXX-XXX.ngrok-free.app`
3. Use essa URL no QR code para acesso externo

---

## 📱 Testar com Celular

### **Passo 1: Gerar QR Code**
1. Acesse: http://localhost:8080
2. Clique em "Gerar QR Code"
3. Salve ou imprima o QR

### **Passo 2: Escanear**
1. Abra câmera do celular
2. Escaneie o QR code
3. Aceite o termo de consentimento
4. Clique em "Iniciar Participação"

### **Passo 3: Monitorar**
1. Volte ao dashboard: http://localhost:8080
2. Veja o dispositivo aparecer
3. Monitore screenshots em tempo real

---

## 🐛 Problemas Comuns

### **Problema: venv não ativa**
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
.\venv\Scripts\Activate.ps1
```

### **Problema: Porta 8080 em uso**
```powershell
# Matar processo
Get-Process -Id (Get-NetTCPConnection -LocalPort 8080).OwningProcess | Stop-Process -Force

# Ou usar outra porta
.\START_SISTEMA.ps1 -Port 8081
```

### **Problema: MCPs não aparecem no Cursor**
1. Verificar arquivo: `C:\Users\italo\.cursor\mcp.json`
2. Fechar Cursor COMPLETAMENTE
3. Reabrir Cursor
4. Ir em Settings > Tools

### **Problema: Ngrok não autenticado**
```powershell
ngrok config add-authtoken 33NqYmLDQuWvLLfSUxL6z5NLXEy_49A7agLAzKf6GKZx8gMTC
```

---

## 📊 Verificar Status

```powershell
# Verificar se venv está ativo
$env:VIRTUAL_ENV
# Deve retornar: C:\...\QRCODE\venv

# Verificar servidor
curl http://localhost:8080/api/stats

# Ver logs em tempo real
Get-Content logs/main.log -Tail 20 -Wait

# Listar processos Python
Get-Process | Where-Object {$_.ProcessName -like "*python*"}
```

---

## 🎓 Para Apresentação ao Professor

### **Checklist Final**
- [ ] ✅ Ambiente virtual ativo
- [ ] ✅ Servidor rodando
- [ ] ✅ Ngrok configurado (se necessário)
- [ ] ✅ QR code gerado
- [ ] ✅ Celular testado
- [ ] ✅ Screenshots capturados
- [ ] ✅ Dashboard funcionando
- [ ] ✅ MCPs ativos no Cursor

### **Demonstração em 5 Minutos**
1. **Minuto 1**: Mostrar código Python (VS Code/Cursor)
2. **Minuto 2**: Iniciar sistema com `.\START_SISTEMA.ps1`
3. **Minuto 3**: Abrir dashboard, gerar QR code
4. **Minuto 4**: Escanear com celular, mostrar termo
5. **Minuto 5**: Capturar screenshots, mostrar no dashboard

---

## 📞 Comandos Úteis

```powershell
# Parar todos os processos Python
Get-Process | Where-Object {$_.ProcessName -like "*python*"} | Stop-Process -Force

# Limpar banco de dados
Remove-Item screenshots.db -Force

# Reinstalar dependências
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt --force-reinstall

# Executar Ruff
ruff check src/ --fix
ruff format src/

# Ver estrutura do projeto
tree /F /A
```

---

**Sistema 100% configurado e pronto para demonstração! 🎉**
