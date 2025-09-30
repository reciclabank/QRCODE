# ✅ Configuração Completa - QR Code Jacking TCC

## 📍 Localização do Projeto

```
C:\Users\italo\Desktop\Codigos\gemini_cli_project\QRCODE\
```

---

## 🐍 Ambiente Virtual Python

### **Status: ✅ ATIVO**

```powershell
# Localização do venv
C:\Users\italo\Desktop\Codigos\gemini_cli_project\QRCODE\venv\

# Ativar venv
cd "C:\Users\italo\Desktop\Codigos\gemini_cli_project\QRCODE"
.\venv\Scripts\Activate.ps1

# Verificar se está ativo
python -c "import sys; print(sys.prefix)"
# Output: C:\Users\italo\Desktop\Codigos\gemini_cli_project\QRCODE\venv
```

### **Pacotes Instalados**
- ✅ FastAPI 0.118.0
- ✅ SQLAlchemy 2.0.43
- ✅ Ruff 0.13.2
- ✅ Uvicorn 0.37.0
- ✅ Loguru 0.7.3
- ✅ Pydantic 2.11.9
- ✅ QRCode 8.2
- ✅ Pillow 11.3.0
- ✅ HTTPx 0.28.1
- ✅ Pytest 8.4.2

---

## 🔌 Ngrok - Túnel Externo

### **Status: ✅ CONFIGURADO**

```powershell
# Authtoken configurado
ngrok config add-authtoken 33NqYmLDQuWvLLfSUxL6z5NLXEy_49A7agLAzKf6GKZx8gMTC

# Iniciar túnel
ngrok http 8080

# Ou usar o gerenciador Python
# (implementado em src/tunnel_manager.py)
```

### **Configuração em .env**
```bash
NGROK_AUTHTOKEN=33NqYmLDQuWvLLfSUxL6z5NLXEy_49A7agLAzKf6GKZx8gMTC
TUNNEL_TYPE=ngrok
TUNNEL_PORT=8080
```

---

## 🔧 MCP Servers - Cursor

### **Arquivo de Configuração**
```
C:\Users\italo\.cursor\mcp.json
```

### **Configuração Atual**

```json
{
  "mcpServers": {
    "postgres": {
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-postgres"],
      "env": {
        "POSTGRES_CONNECTION_STRING": "postgresql://postgres:geTF%23df_824(jffhe%40@db.givwzxnndxpdryxykunn.supabase.co:5432/postgres"
      }
    },
    "sequential-thinking": {
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-sequential-thinking"]
    }
  }
}
```

### **MCPs Disponíveis**
1. ✅ **PostgreSQL Server** - Conectado ao Supabase
2. ✅ **Sequential Thinking Server** - Para análise avançada

---

## 🚀 Comandos Essenciais

### **Iniciar Sistema**

```powershell
# 1. Navegar para o projeto
cd "C:\Users\italo\Desktop\Codigos\gemini_cli_project\QRCODE"

# 2. Ativar ambiente virtual
.\venv\Scripts\Activate.ps1

# 3. Iniciar servidor
python main.py
```

### **Iniciar com Ngrok**

```powershell
# Terminal 1: Servidor Python
.\venv\Scripts\Activate.ps1
python main.py

# Terminal 2: Ngrok
ngrok http 8080
```

### **Desenvolvimento**

```powershell
# Ativar venv primeiro
.\venv\Scripts\Activate.ps1

# Verificar código com Ruff
ruff check src/

# Formatar código
ruff format src/

# Executar testes
pytest tests/ -v

# Ver logs
Get-Content logs/main.log -Tail 20 -Wait
```

---

## 📊 Estrutura do Sistema

```
QRCODE/
├── venv/                          # Ambiente virtual isolado
├── src/                           # Código fonte Python
│   ├── attacker_system.py         # Servidor FastAPI
│   ├── database.py                # Modelos SQLAlchemy
│   ├── config.py                  # Configurações
│   ├── qr_generator.py            # Gerador de QR
│   ├── mcp_integration.py         # MCP PostgreSQL + Sequential
│   └── tunnel_manager.py          # Gerenciador Ngrok
├── templates/                     # Templates HTML
│   ├── dashboard.html
│   ├── mobile_agent.html
│   └── qr_generator.html
├── main.py                        # Ponto de entrada
├── .env                           # Variáveis de ambiente
├── requirements.txt               # Dependências
└── pyproject.toml                 # Configuração Ruff
```

---

## 🌐 Endpoints da API

| Método | Endpoint | Descrição |
|--------|----------|-----------|
| `GET` | http://localhost:8080 | Dashboard |
| `GET` | http://localhost:8080/mobile-agent | Agente móvel |
| `POST` | http://localhost:8080/api/register-device | Registrar dispositivo |
| `POST` | http://localhost:8080/api/upload-screenshot | Enviar screenshot |
| `GET` | http://localhost:8080/api/stats | Estatísticas |
| `GET` | http://localhost:8080/api/devices | Listar dispositivos |

---

## 🔍 Verificação de Status

```powershell
# Verificar se venv está ativo
$env:VIRTUAL_ENV
# Deve retornar: C:\Users\italo\Desktop\Codigos\gemini_cli_project\QRCODE\venv

# Verificar Python
python --version
# Deve retornar: Python 3.13.4

# Verificar servidor
curl http://localhost:8080/api/stats
# Deve retornar JSON com estatísticas

# Verificar ngrok
ngrok version
# Deve retornar: ngrok version X.X.X

# Verificar MCPs no Cursor
# Vá em: Cursor Settings > Tools
# Deve mostrar: postgres (6 tools) e sequential-thinking
```

---

## 🐛 Troubleshooting

### **Problema: Venv não ativa**
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
.\venv\Scripts\Activate.ps1
```

### **Problema: Porta 8080 em uso**
```powershell
# Editar .env
PORT=8081

# Ou matar processo
Get-Process -Id (Get-NetTCPConnection -LocalPort 8080).OwningProcess | Stop-Process -Force
```

### **Problema: Ngrok não autenticado**
```powershell
ngrok config add-authtoken 33NqYmLDQuWvLLfSUxL6z5NLXEy_49A7agLAzKf6GKZx8gMTC
```

### **Problema: MCPs não aparecem no Cursor**
1. Reiniciar Cursor completamente
2. Verificar arquivo: `C:\Users\italo\.cursor\mcp.json`
3. Ir em: Cursor Settings > Tools > Installed MCP Servers

---

## ✅ Checklist de Funcionamento

- [x] ✅ Ambiente virtual criado e localizado
- [x] ✅ Todas as dependências instaladas
- [x] ✅ Ruff configurado e sem erros
- [x] ✅ Servidor FastAPI rodando
- [x] ✅ Database SQLite funcionando
- [x] ✅ Ngrok configurado com authtoken
- [x] ✅ Tunnel Manager implementado
- [x] ✅ MCP PostgreSQL configurado no Cursor
- [x] ✅ MCP Sequential Thinking configurado no Cursor
- [ ] ⏳ Testar com dispositivo móvel real

---

## 📞 Próximos Passos

1. **Reiniciar Cursor** para carregar os MCPs
2. **Testar Dashboard**: http://localhost:8080
3. **Gerar QR Code** para teste com celular
4. **Iniciar Ngrok** para acesso externo
5. **Demonstrar para Professor Kleber**

---

**Sistema 100% configurado e pronto para uso! 🎉**
