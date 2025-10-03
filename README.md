# Extrator de Contatos de Email

Script Python para extrair contatos de email de caixas de entrada e saída, remover duplicatas e exportar para CSV e Excel.

## Funcionalidades

✨ **Principais recursos:**
- Extrai contatos de caixas de entrada e saída
- Remove automaticamente emails duplicados
- Extrai nomes dos contatos quando disponíveis
- Conta a frequência de cada contato
- Exporta para CSV e Excel com formatação
- Suporta Gmail, Outlook, Yahoo e outros servidores IMAP
- Interface interativa no terminal

## Requisitos

- Python 3.6 ou superior
- Bibliotecas Python (instaladas via requirements.txt)

## Instalação

1. Clone ou baixe este repositório

2. Instale as dependências:
```bash
pip install -r requirements.txt
```

## Configuração para Gmail

Para usar com Gmail, você precisa:

1. **Ativar a verificação em duas etapas** na sua conta Google
2. **Gerar uma senha de aplicativo**:
   - Acesse: https://myaccount.google.com/apppasswords
   - Selecione "App": Email
   - Selecione "Dispositivo": Outro (nome personalizado)
   - Digite um nome (ex: "Extrator de Emails")
   - Copie a senha gerada (16 caracteres)
   - Use esta senha ao executar o script

## Uso

Execute o script:
```bash
python email_extractor.py
```

O script irá solicitar:
1. Seu endereço de email
2. Sua senha (ou senha de aplicativo)
3. Servidor IMAP a usar
4. Quais caixas de correio processar

### Exemplo de uso:

```
==================================================
  EXTRATOR DE CONTATOS DE EMAIL
==================================================

Endereço de email: seuemail@gmail.com
Senha (ou senha de aplicativo): ****************

Servidores IMAP comuns:
1. Gmail (imap.gmail.com)
2. Outlook/Hotmail (outlook.office365.com)
3. Yahoo (imap.mail.yahoo.com)
4. Outro

Escolha o servidor (1-4): 1

Caixas de correio para processar:
1. Apenas Caixa de Entrada
2. Apenas Itens Enviados
3. Ambas (Entrada e Saída)

Escolha (1-3): 3
```

## Saída

O script gera dois arquivos com timestamp:

1. **CSV** (`contatos_email_YYYYMMDD_HHMMSS.csv`):
   - Formato simples compatível com Excel, Google Sheets, etc.
   - Colunas: Email, Nome, Frequência, Origem

2. **Excel** (`contatos_email_YYYYMMDD_HHMMSS.xlsx`):
   - Formato profissional com formatação
   - Planilha "Contatos" com todos os contatos
   - Planilha "Estatísticas" com informações do processo
   - Colunas com largura ajustada
   - Cabeçalhos formatados

### Formato dos dados:

| Email | Nome | Frequência | Origem |
|-------|------|------------|--------|
| exemplo@email.com | João Silva | 15 | From, To |
| contato@empresa.com | Maria Santos | 8 | To, Cc |

## Funcionalidades Avançadas

### Remoção de Duplicatas
- Emails são comparados em lowercase
- Mantém o nome mais completo quando há duplicatas
- Conta a frequência de interações com cada contato

### Múltiplas Origens
- Identifica se o contato veio de: From (remetente), To (destinatário), Cc (cópia)
- Útil para saber como você conhece cada contato

### Ordenação
- Contatos são ordenados por frequência (mais frequentes primeiro)
- Facilita identificar seus principais contatos

## Servidores IMAP Comuns

| Provedor | Servidor IMAP | Porta |
|----------|---------------|-------|
| Gmail | imap.gmail.com | 993 |
| Outlook/Hotmail | outlook.office365.com | 993 |
| Yahoo | imap.mail.yahoo.com | 993 |
| iCloud | imap.mail.me.com | 993 |

## Solução de Problemas

### Erro de autenticação (Gmail)
- Certifique-se de usar uma senha de aplicativo, não sua senha normal
- Verifique se a verificação em duas etapas está ativa

### Erro de conexão
- Verifique sua conexão com a internet
- Confirme se o servidor IMAP está correto
- Alguns provedores podem bloquear acesso IMAP por padrão

### Nomes de caixas de correio
- Gmail: Use `[Gmail]/Sent Mail` para itens enviados
- Outros: Geralmente `Sent` ou `Sent Items`

## Segurança

⚠️ **Importante:**
- Nunca compartilhe suas senhas ou senhas de aplicativo
- O script não armazena suas credenciais
- Os dados são salvos apenas localmente no seu computador

## Licença

Este script é fornecido "como está" para uso pessoal.

## Suporte

Para problemas ou sugestões, abra uma issue no repositório.
