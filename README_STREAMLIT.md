# 🌐 Extrator de Contatos - Interface Web (Streamlit)

Interface web moderna e interativa para extração de contatos de email.

## ✨ Funcionalidades Extras da Versão Web

- 🎨 **Interface visual moderna** e intuitiva
- 📊 **Gráficos interativos** com top contatos e distribuição
- 🔍 **Busca e filtros em tempo real**
- 📈 **Estatísticas visuais** (métricas, gráficos)
- 💾 **Download direto** dos arquivos (sem salvar localmente)
- ⚡ **Barra de progresso** em tempo real
- 🎯 **Visualização de dados** com tabelas interativas

## 🚀 Instalação

1. Instale as dependências:
```bash
pip install -r requirements.txt
```

Isso instalará:
- `openpyxl` - Para manipulação de arquivos Excel
- `streamlit` - Framework web
- `pandas` - Para manipulação de dados

## ▶️ Como Executar

Execute o comando:
```bash
streamlit run app_streamlit.py
```

O navegador abrirá automaticamente em `http://localhost:8501`

## 🎯 Como Usar

### 1. Configure na Barra Lateral:

#### **Credenciais:**
- 📨 Digite seu endereço de email
- 🔒 Digite sua senha (ou senha de aplicativo)

#### **Servidor:**
- Selecione: Gmail, Outlook, Yahoo ou Outro
- Para Gmail, usa automaticamente `imap.gmail.com`

#### **Caixas de Correio:**
- ✅ Marque "Caixa de Entrada"
- ✅ Marque "Itens Enviados"
- Ou selecione apenas uma delas

### 2. Extraia os Contatos:

- Clique no botão **"🚀 Extrair Contatos"**
- Aguarde o processamento (barra de progresso mostra o status)
- Veja os resultados na tela principal

### 3. Analise os Resultados:

**Métricas:**
- Total de contatos únicos
- Total de interações
- Média de interações por contato

**Tabela Interativa:**
- Busque por nome ou email
- Filtre por frequência mínima
- Ordene por qualquer coluna

**Gráficos:**
- Top 10 contatos mais frequentes
- Distribuição por origem (From/To/Cc)

### 4. Faça o Download:

- 📄 **CSV** - Compatível com qualquer planilha
- 📊 **Excel** - Formato profissional com 2 planilhas:
  - Contatos (dados completos)
  - Estatísticas (resumo da extração)

## 🎨 Interface

### Barra Lateral (Esquerda):
```
⚙️ Configurações
├── 📨 Email
├── 🔒 Senha
├── 🌐 Servidor IMAP
├── 📁 Caixas de Correio
└── 🚀 Botão Extrair
```

### Área Principal (Direita):
```
📧 Título
├── 🔄 Status da Conexão
├── 📊 Métricas (3 colunas)
├── 👥 Tabela de Contatos
│   ├── 🔍 Busca
│   └── Filtro de Frequência
├── 💾 Botões de Download
└── 📈 Gráficos de Análise
```

## 🔧 Recursos da Interface

### Filtros e Busca:
- **Busca textual:** Digite nome ou email para filtrar
- **Frequência mínima:** Mostre apenas contatos com X ou mais interações
- **Ordenação:** Clique nos cabeçalhos da tabela para ordenar

### Visualizações:
- **Tabela scrollável:** Mostra todos os contatos com scroll
- **Gráfico de barras:** Top 10 contatos mais frequentes
- **Distribuição:** Quantos contatos vieram de cada origem

### Download:
- Arquivos gerados em memória (não salvos no disco)
- Download direto pelo navegador
- Nomes com timestamp automático

## 📱 Responsividade

A interface se adapta a diferentes tamanhos de tela:
- 💻 Desktop: Layout em 2 colunas
- 📱 Mobile: Layout em coluna única (barra lateral colapsável)

## ⚡ Performance

- **Streaming:** Atualiza progresso em tempo real
- **Caching:** Streamlit otimiza renderização
- **Eficiente:** Processa milhares de emails sem travar

## 🆚 Comparação: CLI vs Web

| Recurso | CLI (`email_extractor.py`) | Web (`app_streamlit.py`) |
|---------|---------------------------|--------------------------|
| Interface | Terminal/Console | Navegador Web |
| Visualização | Texto | Gráficos + Tabelas |
| Busca/Filtros | Não | Sim, em tempo real |
| Estatísticas | Básicas | Completas + Visual |
| Download | Salva em disco | Download direto |
| Progresso | Texto no terminal | Barra visual |
| Uso | Scripts/Automação | Uso interativo |

## 🎯 Quando usar cada versão?

### Use a versão **CLI** (`email_extractor.py`) quando:
- Precisa automatizar em scripts
- Quer integrar com outros programas
- Prefere linha de comando
- Vai agendar execução automática

### Use a versão **Web** (`app_streamlit.py`) quando:
- Quer interface visual amigável
- Precisa explorar/analisar os dados
- Quer mostrar para outras pessoas
- Prefere clicar a digitar comandos

## 🔒 Segurança

- **Dados locais:** Tudo processa na sua máquina
- **Sem armazenamento:** Não salva credenciais
- **Conexão direta:** Conecta direto ao servidor IMAP
- **HTTPS/SSL:** Usa conexão segura (IMAP_SSL)

## 🐛 Solução de Problemas

### Erro: "Address already in use"
- Outra instância do Streamlit está rodando
- Feche outras janelas ou mude a porta:
```bash
streamlit run app_streamlit.py --server.port 8502
```

### Interface não abre automaticamente
- Abra manualmente: http://localhost:8501
- Ou verifique a URL no terminal

### Erro de importação do Streamlit
- Reinstale: `pip install streamlit --upgrade`
- Verifique a instalação: `streamlit --version`

## 🎓 Dicas de Uso

1. **Gmail:** Use sempre senha de aplicativo (não a senha normal)
2. **Filtros:** Use frequência > 2 para ver apenas contatos recorrentes
3. **Busca:** Busque por domínio: "@empresa.com" para ver todos de uma empresa
4. **Downloads:** Baixe ambos os formatos (CSV para análise, Excel para apresentação)
5. **Performance:** Para contas grandes (10k+ emails), processe apenas a caixa necessária

## 📦 Estrutura do Projeto

```
email-extractor/
├── email_extractor.py      # Versão CLI (linha de comando)
├── app_streamlit.py         # Versão Web (este arquivo)
├── requirements.txt         # Dependências Python
├── README.md               # Documentação CLI
├── README_STREAMLIT.md     # Documentação Web (este arquivo)
└── .gitignore             # Arquivos a ignorar no git
```

## 🚀 Próximos Passos

Melhorias possíveis:
- [ ] Salvar configurações entre sessões
- [ ] Múltiplas contas de email
- [ ] Exportar para Google Contacts
- [ ] Detectar emails corporativos vs pessoais
- [ ] Agrupar por domínio
- [ ] Histórico de extrações

## 📄 Licença

Uso livre para fins pessoais.

---

**Desenvolvido com ❤️ usando Streamlit**
