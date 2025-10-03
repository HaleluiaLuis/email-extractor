# 📧 Email Contact Extractor

[![Python](https://img.shields.io/badge/Python-3.6+-blue.svg)](https://www.python.org/downloads/)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.28+-red.svg)](https://streamlit.io/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

> Extrator inteligente de contatos de email com interface web moderna. Remove duplicatas automaticamente e exporta para CSV/Excel.

## ✨ Funcionalidades

- 📥 **Extração de múltiplas caixas**: Entrada, Saída e personalizadas
- 🚫 **Anti-duplicatas**: Sistema garantido de deduplicação
- 🌐 **Interface Web moderna**: Feito com Streamlit
- 📊 **Exportação múltipla**: CSV e Excel formatado
- 🔍 **Busca e filtros**: Em tempo real na interface
- 📈 **Gráficos e estatísticas**: Visualização dos dados
- 🏢 **Suporte corporativo**: Gmail, Outlook, Office 365 e servidores personalizados
- ⚡ **Detecção automática**: Identifica caixas de correio disponíveis

## 🖼️ Screenshots

### Interface Principal
![Interface](docs/screenshot-main.png)

### Resultados e Exportação
![Resultados](docs/screenshot-results.png)

## 🚀 Instalação Rápida

### Pré-requisitos
- Python 3.6 ou superior
- pip (gerenciador de pacotes Python)

### Passo 1: Clone o repositório
```bash
git clone https://github.com/seu-usuario/email-extractor.git
cd email-extractor
```

### Passo 2: Instale as dependências
```bash
pip install -r requirements.txt
```

### Passo 3: Execute a aplicação
```bash
streamlit run app_streamlit.py
```

A aplicação abrirá automaticamente no navegador em `http://localhost:8501`

## 📖 Como Usar

### Interface Web (Recomendado)

1. **Configure as credenciais**:
   - Digite seu email
   - Digite sua senha (ou senha de aplicativo para Gmail)

2. **Selecione o servidor IMAP**:
   - Gmail: `imap.gmail.com`
   - Outlook: `outlook.office365.com`
   - Email Corporativo: Configure manualmente

3. **Teste a conexão**:
   - Clique em "🔍 Testar Conexão"
   - Veja as caixas disponíveis

4. **Extraia os contatos**:
   - Selecione as caixas desejadas
   - Clique em "🚀 Extrair Contatos"
   - Aguarde o processamento

5. **Baixe os resultados**:
   - Formato CSV: Compatível com qualquer planilha
   - Formato Excel: Profissional com estatísticas

### Linha de Comando (CLI)

Também disponível versão CLI para scripts e automação:

```bash
python email_extractor.py
```

## 🔐 Configuração para Provedores

### Gmail

1. Ative a verificação em duas etapas
2. Acesse: https://myaccount.google.com/apppasswords
3. Gere uma senha de aplicativo
4. Use essa senha no script (16 caracteres)

### Outlook / Office 365

- Use suas credenciais normais do Outlook
- Servidor: `outlook.office365.com`
- Porta: 993 (IMAP/SSL)

### Email Corporativo

1. Abra o Outlook Desktop
2. Vá em: Arquivo → Configurações da Conta
3. Veja as configurações IMAP
4. Use os mesmos valores no script

## 📋 Funcionalidades Detalhadas

### Sistema Anti-Duplicatas
- Normalização automática (lowercase)
- Chave única por email
- Remove caracteres especiais
- Mantém o nome mais completo

### Detecção Inteligente
- Lista todas as caixas disponíveis
- Identifica "Sent" automaticamente
- Suporta múltiplos formatos
- Modo manual para casos especiais

### Exportação Avançada

**CSV:**
- UTF-8 com BOM (compatível com Excel)
- Colunas: Email, Nome, Frequência, Origem

**Excel:**
- 2 planilhas: Contatos + Estatísticas
- Formatação profissional
- Colunas auto-ajustadas
- Cabeçalhos coloridos

### Análises e Visualizações
- Top 10 contatos mais frequentes
- Distribuição por origem (From/To/Cc)
- Métricas de interação
- Filtros em tempo real

## 🛠️ Tecnologias

- **Python 3.6+**: Linguagem principal
- **Streamlit**: Framework web
- **imaplib**: Protocolo IMAP
- **openpyxl**: Manipulação de Excel
- **pandas**: Análise de dados
- **email**: Parsing de mensagens

## 📁 Estrutura do Projeto

```
email-extractor/
├── app_streamlit.py          # Interface web (Streamlit)
├── email_extractor.py         # Versão CLI
├── requirements.txt           # Dependências Python
├── README.md                  # Este arquivo
├── README_STREAMLIT.md        # Documentação da versão web
├── TROUBLESHOOTING.md         # Guia de resolução de problemas
├── LICENSE                    # Licença MIT
├── .gitignore                 # Arquivos ignorados
└── docs/                      # Documentação adicional
    └── screenshots/           # Capturas de tela
```

## 🐛 Resolução de Problemas

### Servidor IMAP não encontrado
```
Erro: [Errno 11001] getaddrinfo failed
```
**Solução**: Verifique o servidor IMAP. Tente `imap.seudominio.com` ou `mail.seudominio.com`

### Erro de autenticação
```
Erro: LOGIN failed
```
**Solução**: 
- Gmail: Use senha de aplicativo
- Outros: Verifique email e senha

### Emails "duplicados"
Verifique os domínios: `@gmail.com` vs `@googlemail.com` são emails diferentes!

Mais detalhes em [TROUBLESHOOTING.md](TROUBLESHOOTING.md)

## 📊 Estatísticas do Projeto

- **Linguagem**: Python
- **Interface**: Web (Streamlit) + CLI
- **Licença**: MIT
- **Status**: Ativo e mantido

## 🤝 Contribuindo

Contribuições são bem-vindas! Sinta-se livre para:

1. Fazer um Fork do projeto
2. Criar uma branch para sua feature (`git checkout -b feature/MinhaFeature`)
3. Commit suas mudanças (`git commit -m 'Adiciona MinhaFeature'`)
4. Push para a branch (`git push origin feature/MinhaFeature`)
5. Abrir um Pull Request

### Ideias para Contribuir
- [ ] Suporte a mais provedores (iCloud, ProtonMail, etc.)
- [ ] Exportar para Google Contacts
- [ ] Detecção de emails corporativos vs pessoais
- [ ] Agrupamento por domínio
- [ ] Múltiplas contas simultâneas
- [ ] API REST

## 📝 Changelog

### v2.0.0 (2025-10-03)
- ✨ Interface web com Streamlit
- 🔍 Detecção automática de caixas
- 📊 Gráficos e estatísticas
- 🎨 Design moderno e responsivo
- 🔧 Melhorias no anti-duplicatas

### v1.0.0 (2025-10-03)
- 🎉 Versão inicial CLI
- 📧 Extração de contatos
- 💾 Exportação CSV/Excel
- 🚫 Sistema anti-duplicatas

## 📄 Licença

Este projeto está licenciado sob a Licença MIT - veja o arquivo [LICENSE](LICENSE) para detalhes.

## 👨‍💻 Autor

**Seu Nome**
- GitHub: [@seu-usuario](https://github.com/seu-usuario)
- Email: seu@email.com

## 🌟 Agradecimentos

- [Streamlit](https://streamlit.io/) pela framework web incrível
- [OpenPyXL](https://openpyxl.readthedocs.io/) pela manipulação de Excel
- Comunidade Python pelo suporte

## 📞 Suporte

- 📖 [Documentação Completa](README_STREAMLIT.md)
- 🐛 [Guia de Problemas](TROUBLESHOOTING.md)
- 💬 [Issues no GitHub](https://github.com/seu-usuario/email-extractor/issues)

---

**⭐ Se este projeto foi útil, deixe uma estrela no GitHub!**

Made with ❤️ and Python
