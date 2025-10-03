# 🔧 Guia de Resolução de Problemas

## ❌ Problema: Email Duplicado

### Causa:
O sistema **JÁ** remove duplicatas automaticamente usando o email normalizado (lowercase) como chave única. Se você viu duplicatas, pode ser:

1. **Emails diferentes mas similares**: 
   - `noreply@xamuzhost.com` vs `noreply@xamuzhost.net` (domínios diferentes!)
   - São emails DIFERENTES, não duplicatas

2. **Cache do navegador**:
   - Dados antigos carregados

### Solução Garantida:

O sistema agora:
- ✅ Normaliza todos os emails: `lowercase + trim`
- ✅ Remove caracteres especiais: `< >`
- ✅ Usa email como chave única no dicionário
- ✅ **IMPOSSÍVEL ter duplicatas** do mesmo email

**Para verificar:**
1. Olhe o domínio completo: `@xamuzhost.com` vs `@xamuzhost.net`
2. Pressione `Ctrl+F5` para limpar cache do navegador
3. Execute novamente a extração

---

## ❌ Problema: Erro UnboundLocalError

### Erro Completo:
```
UnboundLocalError: cannot access local variable 'status_placeholder' where it is not associated with a value
```

### Causa:
Variável sendo usada antes de ser criada (problema de ordem no código).

### Solução:
✅ **JÁ CORRIGIDO** na última atualização!

**Se ainda aparecer:**

1. **Limpe o cache do Streamlit:**
   ```cmd
   rmdir /s /q %userprofile%\.streamlit\cache
   ```

2. **Reinicie o Streamlit:**
   - Pressione `Ctrl+C` no terminal
   - Execute novamente:
   ```cmd
   python -m streamlit run app_streamlit.py
   ```

3. **Recarregue a página:**
   - Pressione `F5` no navegador
   - Ou `Ctrl+F5` (recarrega sem cache)

---

## 🔄 Como Reiniciar Corretamente

### Passo 1: Pare o Streamlit
No terminal onde está rodando, pressione:
```
Ctrl+C
```

### Passo 2: Limpe o cache (opcional mas recomendado)
```cmd
rmdir /s /q %userprofile%\.streamlit\cache
```

### Passo 3: Inicie novamente
```cmd
cd c:\Users\Halel\Documents\scripts\email-extractor
python -m streamlit run app_streamlit.py
```

### Passo 4: Limpe o cache do navegador
Pressione `Ctrl+F5` na página do Streamlit

---

## 📋 Checklist de Verificação

Antes de reportar um problema, verifique:

- [ ] Reiniciei o Streamlit (Ctrl+C e rodar novamente)?
- [ ] Limpei o cache (F5 ou Ctrl+F5 no navegador)?
- [ ] Tenho a versão mais recente do arquivo?
- [ ] Verifiquei se os "emails duplicados" têm domínios diferentes?
- [ ] Testei a conexão antes de extrair?

---

## 🐛 Problemas Conhecidos e Soluções

### 1. "Caixa Sent não encontrada"
**Solução:**
1. Use o botão "🔍 Testar Conexão"
2. Veja a lista de caixas disponíveis
3. Use o modo "Manual" e copie o nome exato

### 2. "Servidor IMAP não encontrado"
**Solução:**
- Verifique o nome do servidor (imap.seudominio.com)
- Tente porta 993 (SSL) ou 143 (sem SSL)
- Consulte as configurações do Outlook

### 3. "Erro de autenticação"
**Solução:**
- Gmail: Use senha de aplicativo (não a senha normal)
- Corporativo: Use a mesma senha do Outlook
- Verifique se o email está correto

### 4. "Muito lento / Travando"
**Solução:**
- Processe uma caixa por vez
- Use filtro de frequência mínima > 1
- Contas com 10k+ emails podem demorar

---

## 💡 Dicas de Uso

### Evitar Duplicatas:
- O sistema JÁ faz isso automaticamente
- Verifique se são realmente emails diferentes (domínios diferentes)
- Use a busca para filtrar emails similares

### Melhor Performance:
- Processe apenas as caixas necessárias
- Use modo "Manual" se souber os nomes exatos
- Não processe Lixeira/Spam (desnecessário)

### Melhores Resultados:
- Use "Teste de Conexão" primeiro
- Veja quais caixas existem
- Escolha apenas Inbox e Sent para começar

---

## 📞 Ainda com Problemas?

1. **Verifique o terminal** - Erros aparecem lá
2. **Tire um print** do erro completo
3. **Anote** o que estava fazendo quando deu erro
4. **Tente** os passos de "Como Reiniciar Corretamente"

---

**Última atualização:** 3 de outubro de 2025
**Versão do Script:** 2.0 (Streamlit com detecção automática)
