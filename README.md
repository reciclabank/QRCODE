# 🎯 Sistema QR Code Jacking TCC - Versão Python

## ✅ Sistema Completo Migrado para Python

Sistema de demonstração acadêmica de QR Code Jacking como vetor de ataque cibernético, desenvolvido para TCC com foco em ética e educação.

---

## 🚀 Início Rápido

### **1. Instalar Dependências**

```powershell
python setup_python.py
```

### **2. Configurar Ambiente**

Edite o arquivo `.env` se necessário (já configurado com SQLite):

```bash
DATABASE_URL=sqlite:///./screenshots.db
HOST=0.0.0.0
PORT=8080
```

### **3. Iniciar Servidor**

```powershell
python main.py
```

### **4. Acessar Dashboard**

Abra no navegador: **http://localhost:8080**

---

## 📦 Tecnologias Utilizadas

- **Backend**: Python 3.11+ com FastAPI
- **Database**: SQLite (com suporte PostgreSQL)
- **Frontend**: HTML/CSS/JavaScript com Jinja2
- **QR Codes**: biblioteca `qrcode`
- **Logging**: Loguru
- **Code Quality**: Ruff + Black
- **MCP**: PostgreSQL Integration + Sequential Thinking

---

## 📂 Estrutura do Projeto

```
QRCODE/
├── src/                       # Código fonte Python
│   ├── attacker_system.py     # Servidor FastAPI principal
│   ├── database.py            # Modelos SQLAlchemy
│   ├── config.py              # Configurações Pydantic
│   ├── qr_generator.py        # Gerador de QR codes
│   └── mcp_integration.py     # MCP PostgreSQL + Sequential
├── templates/                 # Templates Jinja2
│   ├── dashboard.html         # Dashboard em tempo real
│   ├── mobile_agent.html      # Agente móvel
│   └── qr_generator.html      # Gerador de QR
├── main.py                    # Ponto de entrada
├── setup_python.py            # Setup automatizado
├── requirements.txt           # Dependências
├── pyproject.toml             # Configuração Ruff/Black
└── .env                       # Variáveis de ambiente
```

---

## 🎬 Fluxo de Uso

### **Passo 1: Preparação**

1. Execute `python setup_python.py` para instalar tudo
2. Inicie o servidor: `python main.py`
3. Acesse: http://localhost:8080

### **Passo 2: Gerar QR Code**

1. No dashboard, clique em **"Gerar QR Code"**
2. QR code será criado automaticamente
3. Salve a imagem para impressão ou exibição

### **Passo 3: Participante Escaneia**

1. Participante escaneia o QR code
2. Abre a página `mobile_agent.html`
3. Aceita termo de consentimento
4. Clica em "Iniciar Participação"
5. Sistema solicita permissão de captura de tela
6. Screenshots são enviados automaticamente

### **Passo 4: Monitoramento**

1. Dashboard atualiza em tempo real
2. Lista dispositivos conectados
3. Exibe screenshots capturados
4. Estatísticas de sessão

---

## 📡 Endpoints da API

| Método | Endpoint | Descrição |
|--------|----------|-----------|
| `GET` | `/` | Dashboard principal |
| `GET` | `/mobile-agent` | Agente móvel |
| `POST` | `/api/register-device` | Registra dispositivo |
| `POST` | `/api/upload-screenshot` | Recebe screenshot |
| `GET` | `/api/screenshots/{device_id}` | Lista screenshots |
| `GET` | `/api/devices` | Lista dispositivos |
| `GET` | `/api/stats` | Estatísticas do sistema |

---

## 🔒 Aspectos Éticos

### **✅ Requisitos Obrigatórios**

- ✅ Termo de consentimento explícito
- ✅ Participação voluntária
- ✅ Dados anonimizados
- ✅ Ambiente controlado (acadêmico)
- ✅ Supervisor presente (Professor Kleber)
- ✅ Exclusão de dados após demonstração

### **⚠️ Uso Restrito**

Este sistema é **exclusivamente para fins educacionais**:
- Demonstrações em sala de aula
- Pesquisa acadêmica supervisionada
- Conscientização sobre segurança cibernética

**Uso não autorizado é ilegal e antiético.**

---

## 🛠️ Desenvolvimento

### **Executar Diagnóstico**

```powershell
ruff check .
```

### **Formatar Código**

```powershell
ruff format .
```

### **Testes**

```powershell
pytest tests/ -v
```

### **Ver Logs**

```powershell
Get-Content logs/main.log -Tail 50
```

---

## 🐛 Troubleshooting

### **Problema: SQLite não encontrado**

```powershell
python setup_python.py
```

### **Problema: Porta 8080 em uso**

Edite `.env`:
```
PORT=8081
```

### **Problema: Screenshots não aparecem**

1. Verifique se o dispositivo aceitou permissão de captura de tela
2. Abra DevTools no celular (Safari/Chrome Remote Debug)
3. Verifique erros no console JavaScript

---

## 📊 Features Implementadas

### **Backend**
- ✅ FastAPI server completo
- ✅ SQLAlchemy ORM
- ✅ Fallback PostgreSQL → SQLite
- ✅ Logging estruturado
- ✅ MCP PostgreSQL + Sequential Thinking
- ✅ Endpoints REST completos

### **Frontend**
- ✅ Dashboard responsivo
- ✅ Agente móvel funcional
- ✅ Gerador de QR codes
- ✅ Auto-refresh (5 segundos)
- ✅ Termo de consentimento

### **Segurança**
- ✅ Validação de inputs
- ✅ Termo de consentimento obrigatório
- ✅ Logs de auditoria
- ✅ Ambiente controlado

---

## 📝 Próximas Melhorias

### **Prioridade Alta**
- [ ] Implementar captura real sem `getDisplayMedia()` (requer app nativo)
- [ ] Ngrok integration com authtoken
- [ ] Validação backend do termo de consentimento
- [ ] Exportação de relatórios em PDF

### **Prioridade Média**
- [ ] PostgreSQL em produção
- [ ] Testes automatizados completos
- [ ] Dashboard com WebSockets
- [ ] Notificações em tempo real

### **Prioridade Baixa**
- [ ] Docker container
- [ ] CI/CD pipeline
- [ ] Documentação expandida

---

## 👥 Contribuidores

- **Estudante TCC**: Desenvolvimento e pesquisa
- **Professor Kleber**: Supervisão acadêmica

---

## 📄 Licença

Este projeto é desenvolvido exclusivamente para fins educacionais e acadêmicos. Uso comercial ou malicioso é estritamente proibido.

---

## 📞 Suporte

Para dúvidas sobre o projeto, consulte:
- `SISTEMA_ATAQUE_ETICO.md` - Documentação técnica
- `logs/main.log` - Logs de execução
- Professor supervisor

---

**⚠️ ATENÇÃO**: Este sistema demonstra técnicas de hacking ético. Use apenas em ambientes controlados com consentimento explícito.
