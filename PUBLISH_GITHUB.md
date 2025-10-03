# 🚀 Guia de Publicação no GitHub

## Passo a Passo para Publicar o Projeto

### 1. Inicialize o Repositório Git Local

Abra o terminal na pasta do projeto e execute:

```cmd
cd c:\Users\Halel\Documents\scripts\email-extractor
git init
```

### 2. Configure suas informações do Git (se ainda não configurou)

```cmd
git config --global user.name "Seu Nome"
git config --global user.email "seu@email.com"
```

### 3. Adicione todos os arquivos

```cmd
git add .
```

### 4. Faça o primeiro commit

```cmd
git commit -m "🎉 Versão inicial: Extrator de contatos de email com Streamlit"
```

### 5. Crie um Repositório no GitHub

1. Acesse: https://github.com/new
2. Nome do repositório: `email-contact-extractor`
3. Descrição: "Extrator inteligente de contatos de email com interface web moderna"
4. Escolha: **Público** ou **Privado**
5. **NÃO** inicialize com README, .gitignore ou licença (já temos)
6. Clique em "Create repository"

### 6. Conecte o Repositório Local ao GitHub

O GitHub vai mostrar comandos. Use estes (substitua SEU-USUARIO):

```cmd
git remote add origin https://github.com/SEU-USUARIO/email-contact-extractor.git
git branch -M main
git push -u origin main
```

### 7. Pronto! 🎉

Seu projeto está no GitHub! Acesse:
```
https://github.com/SEU-USUARIO/email-contact-extractor
```

---

## 📸 Adicionar Screenshots (Opcional mas Recomendado)

### Passo 1: Crie a pasta de documentação
```cmd
mkdir docs
mkdir docs\screenshots
```

### Passo 2: Tire screenshots da aplicação
1. Execute o Streamlit
2. Tire prints da tela
3. Salve como:
   - `docs/screenshots/main-interface.png`
   - `docs/screenshots/results.png`
   - `docs/screenshots/export.png`

### Passo 3: Adicione ao Git
```cmd
git add docs/
git commit -m "📸 Adiciona screenshots da aplicação"
git push
```

---

## 🏷️ Criar Releases

### Versão 1.0.0

1. No GitHub, vá em "Releases" → "Create a new release"
2. Tag: `v1.0.0`
3. Título: `v1.0.0 - Primeira Versão Estável`
4. Descrição:
```markdown
## 🎉 Primeira Versão Estável

### ✨ Funcionalidades
- Interface web com Streamlit
- Extração de contatos de múltiplas caixas
- Sistema anti-duplicatas garantido
- Exportação para CSV e Excel
- Gráficos e estatísticas
- Suporte a Gmail, Outlook e servidores corporativos

### 📦 Como Usar
1. Clone o repositório
2. Instale as dependências: `pip install -r requirements.txt`
3. Execute: `streamlit run app_streamlit.py`

### 📖 Documentação
Veja o [README](https://github.com/SEU-USUARIO/email-contact-extractor/blob/main/README.md)
```

---

## 🔄 Atualizações Futuras

Quando fizer mudanças:

```cmd
# Veja o que mudou
git status

# Adicione as mudanças
git add .

# Faça commit com mensagem descritiva
git commit -m "✨ Adiciona suporte a nova funcionalidade X"

# Envie para o GitHub
git push
```

### Tipos de Commits (Conventional Commits)

Use emojis e prefixos:
- `✨ feat:` Nova funcionalidade
- `🐛 fix:` Correção de bug
- `📚 docs:` Documentação
- `💄 style:` Formatação, estilo
- `♻️ refactor:` Refatoração de código
- `⚡ perf:` Melhoria de performance
- `✅ test:` Adiciona testes
- `🔧 chore:` Configuração, build

Exemplos:
```cmd
git commit -m "✨ feat: Adiciona suporte a múltiplas contas"
git commit -m "🐛 fix: Corrige erro de duplicatas"
git commit -m "📚 docs: Atualiza guia de instalação"
```

---

## 🌟 Melhorar o Repositório

### Badge no README

Adicione badges legais ao README:

```markdown
![GitHub stars](https://img.shields.io/github/stars/SEU-USUARIO/email-contact-extractor?style=social)
![GitHub forks](https://img.shields.io/github/forks/SEU-USUARIO/email-contact-extractor?style=social)
![GitHub issues](https://img.shields.io/github/issues/SEU-USUARIO/email-contact-extractor)
```

### Topics (Tags)

No GitHub, adicione tags:
- `python`
- `streamlit`
- `email-extractor`
- `imap`
- `contact-management`
- `data-export`
- `csv-export`
- `excel`

### Descrição do Repositório

Na página principal, clique no ⚙️ e adicione:
- **Description**: "Extrator inteligente de contatos de email com interface web moderna 📧"
- **Website**: URL do app hospedado (se tiver)
- **Topics**: As tags acima

---

## 📱 GitHub Pages (Opcional)

Para hospedar documentação:

1. Crie branch `gh-pages`
2. Configure em Settings → Pages
3. Escolha branch `gh-pages`
4. Acesse: `https://SEU-USUARIO.github.io/email-contact-extractor/`

---

## 🔒 Segurança

### Nunca Commite:
- ❌ Senhas ou credenciais
- ❌ Arquivos `.env`
- ❌ Dados pessoais de contatos
- ❌ Arquivos de saída (*.csv, *.xlsx)

### O .gitignore já protege:
- ✅ Credenciais
- ✅ Arquivos de saída
- ✅ Cache do Python
- ✅ Configurações locais

---

## 🤝 Colaboração

### Permitir Contribuições

1. Crie arquivo `CONTRIBUTING.md`:
```markdown
# Como Contribuir

1. Fork o projeto
2. Crie uma branch: `git checkout -b feature/NovaFeature`
3. Commit: `git commit -m 'Adiciona NovaFeature'`
4. Push: `git push origin feature/NovaFeature`
5. Abra um Pull Request
```

2. Crie templates de Issues (.github/ISSUE_TEMPLATE/)

---

## 📊 Estatísticas

Adicione ao README:

```markdown
## Estatísticas

![GitHub stats](https://github-readme-stats.vercel.app/api?username=SEU-USUARIO&repo=email-contact-extractor&show_icons=true)
```

---

## ✅ Checklist Final

Antes de publicar, verifique:

- [ ] .gitignore configurado (protege credenciais)
- [ ] README completo e claro
- [ ] LICENSE adicionada (MIT)
- [ ] requirements.txt atualizado
- [ ] Código comentado e limpo
- [ ] Sem dados sensíveis no código
- [ ] Screenshots adicionadas
- [ ] Testes básicos funcionando

---

**Está pronto para publicar!** 🚀

Qualquer dúvida, consulte:
- https://docs.github.com/pt/get-started
- https://www.youtube.com/results?search_query=git+github+tutorial+portugues
