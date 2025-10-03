#!/usr/bin/env python3
"""
Interface Web para Extração de Contatos de Email
Usando Streamlit
"""

import streamlit as st
import imaplib
import email
from email.header import decode_header
import re
import csv
from datetime import datetime
import openpyxl
from openpyxl.styles import Font, PatternFill
import pandas as pd
import io
import time


class EmailExtractorStreamlit:
    def __init__(self, email_address, password, imap_server, imap_port=993):
        """Inicializa o extrator de emails"""
        self.email_address = email_address
        self.password = password
        self.imap_server = imap_server
        self.imap_port = imap_port
        self.contacts = {}
        self.mail = None
        
    def connect(self):
        """Conecta ao servidor IMAP"""
        try:
            # Tenta conectar ao servidor IMAP
            self.mail = imaplib.IMAP4_SSL(self.imap_server, port=self.imap_port)
            self.mail.login(self.email_address, self.password)
            return True, f"✓ Conectado com sucesso ao {self.imap_server}:{self.imap_port}!"
        except imaplib.IMAP4.error as e:
            return False, f"✗ Erro de autenticação: {str(e)}\n\n💡 Verifique:\n• Email está correto?\n• Senha está correta?\n• Para Gmail, use senha de aplicativo\n• Para emails corporativos, use a mesma senha do Outlook"
        except Exception as e:
            error_msg = str(e)
            if "11001" in error_msg or "getaddrinfo" in error_msg:
                # Sugere alternativas baseado no domínio do email
                domain = self.email_address.split('@')[1] if '@' in self.email_address else ''
                suggestions = []
                
                if domain:
                    suggestions.append(f"• imap.{domain}")
                    suggestions.append(f"• mail.{domain}")
                    if 'outlook' not in domain.lower() and 'office365' not in domain.lower():
                        suggestions.append(f"• outlook.office365.com (se usar Office 365)")
                
                suggestions_text = "\n".join(suggestions) if suggestions else "• Consulte o suporte de TI da sua empresa"
                
                return False, f"✗ Servidor IMAP não encontrado: {self.imap_server}:{self.imap_port}\n\n💡 Tente:\n{suggestions_text}"
            elif "timed out" in error_msg or "timeout" in error_msg:
                return False, f"✗ Tempo esgotado ao conectar: {self.imap_server}:{self.imap_port}\n\n💡 Possíveis causas:\n• Firewall bloqueando a porta {self.imap_port}\n• Servidor está offline\n• Porta incorreta (tente 143 ou 993)"
            elif "SSL" in error_msg or "certificate" in error_msg:
                return False, f"✗ Erro de certificado SSL: {self.imap_server}:{self.imap_port}\n\n💡 O servidor pode não suportar SSL na porta {self.imap_port}\nTente porta 143 (sem SSL)"
            else:
                return False, f"✗ Erro ao conectar: {error_msg}\n\nServidor: {self.imap_server}:{self.imap_port}"
    
    def extract_email_address(self, text):
        """Extrai endereços de email de um texto"""
        if not text:
            return []
        
        email_pattern = r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b'
        emails = re.findall(email_pattern, str(text))
        return emails
    
    def extract_name(self, header):
        """Extrai o nome do cabeçalho do email"""
        if not header:
            return ""
        
        decoded = decode_header(header)
        name = ""
        
        for part, encoding in decoded:
            if isinstance(part, bytes):
                try:
                    name += part.decode(encoding or 'utf-8')
                except:
                    name += part.decode('utf-8', errors='ignore')
            else:
                name += str(part)
        
        name = re.sub(r'<.*?>', '', name).strip()
        return name
    
    def list_mailboxes(self):
        """Lista todas as caixas de correio disponíveis"""
        try:
            status, mailboxes = self.mail.list()
            if status == 'OK':
                mailbox_list = []
                for mailbox in mailboxes:
                    # Decodifica o nome da caixa
                    mailbox_name = mailbox.decode() if isinstance(mailbox, bytes) else str(mailbox)
                    mailbox_list.append(mailbox_name)
                return True, mailbox_list
            return False, []
        except Exception as e:
            return False, []
    
    def process_mailbox(self, mailbox, progress_bar, status_text):
        """Processa uma caixa de correio e extrai contatos"""
        try:
            # Tenta selecionar a caixa
            status, data = self.mail.select(mailbox)
            
            if status != 'OK':
                return False, f"Não foi possível acessar a caixa: {mailbox}"
            
            status_text.text(f"📥 Processando caixa: {mailbox}")
            
            status, messages = self.mail.search(None, 'ALL')
            
            if status != 'OK':
                return False, f"Não foi possível acessar {mailbox}"
            
            email_ids = messages[0].split()
            total = len(email_ids)
            
            if total == 0:
                return True, f"Nenhum email encontrado em {mailbox}"
            
            status_text.text(f"📧 Encontrados {total} emails em {mailbox}")
            
            # Processa cada email
            for i, email_id in enumerate(email_ids, 1):
                try:
                    # Atualiza progresso
                    progress = i / total
                    progress_bar.progress(progress)
                    
                    if i % 10 == 0 or i == total:
                        status_text.text(f"📊 Processando: {i}/{total} emails")
                    
                    status, msg_data = self.mail.fetch(email_id, '(RFC822)')
                    
                    if status != 'OK':
                        continue
                    
                    msg = email.message_from_bytes(msg_data[0][1])
                    
                    # Extrai FROM
                    from_header = msg.get('From', '')
                    from_emails = self.extract_email_address(from_header)
                    from_name = self.extract_name(from_header)
                    
                    for email_addr in from_emails:
                        self.add_contact(email_addr, from_name, 'From')
                    
                    # Extrai TO
                    to_header = msg.get('To', '')
                    to_emails = self.extract_email_address(to_header)
                    
                    for email_addr in to_emails:
                        to_name = self.extract_name(to_header)
                        self.add_contact(email_addr, to_name, 'To')
                    
                    # Extrai CC
                    cc_header = msg.get('Cc', '')
                    cc_emails = self.extract_email_address(cc_header)
                    
                    for email_addr in cc_emails:
                        cc_name = self.extract_name(cc_header)
                        self.add_contact(email_addr, cc_name, 'Cc')
                
                except Exception as e:
                    continue
            
            return True, f"✓ Caixa {mailbox} processada com sucesso"
            
        except Exception as e:
            return False, f"✗ Erro ao processar {mailbox}: {str(e)}"
    
    def add_contact(self, email_addr, name, source):
        """Adiciona um contato ao dicionário (evita duplicatas - garantido!)"""
        # Normaliza: lowercase e remove espaços
        email_addr = email_addr.lower().strip()
        
        # Remove caracteres especiais
        email_addr = email_addr.replace('<', '').replace('>', '').strip()
        
        # Valida email
        if len(email_addr) < 5 or '@' not in email_addr:
            return
        
        # CHAVE ÚNICA: Sempre usa o mesmo email normalizado
        # Se já existe, atualiza. Se não existe, cria. NUNCA DUPLICA!
        if email_addr in self.contacts:
            existing = self.contacts[email_addr]
            
            # Atualiza nome se o novo for melhor
            if name and len(name) > len(existing['name']):
                existing['name'] = name
            
            # Incrementa contador de interações
            existing['count'] += 1
            
            # Adiciona nova origem se não tiver
            if source not in existing['sources']:
                existing['sources'].append(source)
        else:
            # Primeira vez que vê este email - adiciona
            self.contacts[email_addr] = {
                'email': email_addr,
                'name': name or 'Sem nome',
                'count': 1,
                'sources': [source]
            }
    
    def get_contacts_dataframe(self):
        """Retorna contatos como DataFrame do pandas"""
        sorted_contacts = sorted(
            self.contacts.values(),
            key=lambda x: x['count'],
            reverse=True
        )
        
        data = {
            'Email': [c['email'] for c in sorted_contacts],
            'Nome': [c['name'] for c in sorted_contacts],
            'Frequência': [c['count'] for c in sorted_contacts],
            'Origem': [', '.join(c['sources']) for c in sorted_contacts]
        }
        
        return pd.DataFrame(data)
    
    def create_excel_file(self):
        """Cria arquivo Excel em memória"""
        output = io.BytesIO()
        workbook = openpyxl.Workbook()
        sheet = workbook.active
        sheet.title = "Contatos"
        
        # Estilo do cabeçalho
        header_fill = PatternFill(start_color="4472C4", end_color="4472C4", fill_type="solid")
        header_font = Font(bold=True, color="FFFFFF")
        
        # Cabeçalhos
        headers = ['Email', 'Nome', 'Frequência', 'Origem']
        for col, header in enumerate(headers, 1):
            cell = sheet.cell(row=1, column=col)
            cell.value = header
            cell.fill = header_fill
            cell.font = header_font
        
        # Dados
        sorted_contacts = sorted(
            self.contacts.values(),
            key=lambda x: x['count'],
            reverse=True
        )
        
        for row, contact in enumerate(sorted_contacts, 2):
            sheet.cell(row=row, column=1).value = contact['email']
            sheet.cell(row=row, column=2).value = contact['name']
            sheet.cell(row=row, column=3).value = contact['count']
            sheet.cell(row=row, column=4).value = ', '.join(contact['sources'])
        
        # Ajusta largura das colunas
        sheet.column_dimensions['A'].width = 35
        sheet.column_dimensions['B'].width = 30
        sheet.column_dimensions['C'].width = 12
        sheet.column_dimensions['D'].width = 20
        
        # Adiciona planilha de estatísticas
        stats_sheet = workbook.create_sheet("Estatísticas")
        stats_sheet['A1'] = "Estatísticas"
        stats_sheet['A1'].font = Font(bold=True, size=14)
        
        stats_sheet['A3'] = "Total de contatos únicos:"
        stats_sheet['B3'] = len(self.contacts)
        
        stats_sheet['A4'] = "Data da extração:"
        stats_sheet['B4'] = datetime.now().strftime("%d/%m/%Y %H:%M:%S")
        
        stats_sheet['A5'] = "Conta de email:"
        stats_sheet['B5'] = self.email_address
        
        workbook.save(output)
        output.seek(0)
        return output
    
    def disconnect(self):
        """Desconecta do servidor"""
        try:
            if self.mail:
                self.mail.close()
                self.mail.logout()
        except:
            pass


def main():
    """Interface Streamlit"""
    
    # Configuração da página
    st.set_page_config(
        page_title="Extrator de Contatos de Email",
        page_icon="📧",
        layout="wide",
        initial_sidebar_state="expanded"
    )
    
    # Título
    st.title("📧 Extrator de Contatos de Email")
    st.markdown("---")
    
    # Sidebar - Configurações
    with st.sidebar:
        st.header("⚙️ Configurações")
        
        email_address = st.text_input(
            "📨 Endereço de Email",
            placeholder="seu@email.com"
        )
        
        password = st.text_input(
            "🔒 Senha",
            type="password",
            help="Para Gmail, use senha de aplicativo"
        )
        
        st.markdown("---")
        
        st.subheader("🌐 Servidor IMAP")
        server_option = st.selectbox(
            "Selecione o provedor",
            ["Gmail", "Outlook/Hotmail", "Office 365 (Microsoft)", "Yahoo", "Email Corporativo", "Outro"]
        )
        
        imap_servers = {
            "Gmail": "imap.gmail.com",
            "Outlook/Hotmail": "outlook.office365.com",
            "Office 365 (Microsoft)": "outlook.office365.com",
            "Yahoo": "imap.mail.yahoo.com"
        }
        
        if server_option == "Email Corporativo":
            st.info("📋 **Como encontrar suas configurações IMAP do Outlook:**")
            
            with st.expander("📖 Veja o passo a passo"):
                st.markdown("""
                **No Outlook Desktop:**
                1. Abra o Outlook
                2. Vá em: **Arquivo** → **Configurações da Conta** → **Configurações da Conta**
                3. Selecione sua conta e clique em **Alterar**
                4. Clique em **Mais Configurações** → **Servidor de Saída**
                5. As configurações IMAP estarão listadas
                
                **Online (webmail da empresa):**
                1. Entre no webmail da sua empresa
                2. Vá em **Configurações** ou **Settings**
                3. Procure por **IMAP/POP** ou **Configurações de Email**
                
                **Valores comuns para emails corporativos:**
                - Exchange/Office 365: `outlook.office365.com`
                - Servidor próprio: `mail.suaempresa.com` ou `imap.suaempresa.com`
                - cPanel: `mail.seudominio.com`
                - Plesk: `mail.seudominio.com`
                """)
            
            st.markdown("---")
            
            col1, col2 = st.columns([3, 1])
            
            with col1:
                imap_server = st.text_input(
                    "📧 Servidor IMAP da sua empresa",
                    placeholder="imap.suaempresa.com ou mail.suaempresa.com",
                    help="Use o mesmo servidor configurado no seu Outlook"
                )
            
            with col2:
                imap_port = st.number_input(
                    "🔌 Porta",
                    min_value=1,
                    max_value=65535,
                    value=993,
                    help="Geralmente 993 (SSL) ou 143"
                )
            
            # Dicas específicas
            if imap_server:
                if not imap_server.startswith(('imap.', 'mail.', 'outlook.')):
                    st.warning(f"⚠️ Servidor geralmente começa com `imap.` ou `mail.`\n\nTente: `imap.{imap_server}` ou `mail.{imap_server}`")
        
        elif server_option == "Outro":
            col1, col2 = st.columns([3, 1])
            
            with col1:
                imap_server = st.text_input(
                    "Digite o servidor IMAP",
                    placeholder="imap.seuservidor.com"
                )
            
            with col2:
                imap_port = st.number_input(
                    "Porta",
                    min_value=1,
                    max_value=65535,
                    value=993
                )
            
            st.caption("💡 Exemplos: imap.seudominio.com, mail.seudominio.com, imap.xamuzhoste.net")
        
        else:
            imap_server = imap_servers[server_option]
            imap_port = 993
            st.info(f"Servidor: `{imap_server}` | Porta: `{imap_port}`")
        
        st.markdown("---")
        
        st.subheader("📁 Caixas de Correio")
        
        mailbox_mode = st.radio(
            "Modo de seleção:",
            ["Automático (Entrada e Enviados)", "Manual (Escolher caixas)"],
            help="Automático tenta detectar as caixas. Manual permite escolher manualmente."
        )
        
        if mailbox_mode == "Automático (Entrada e Enviados)":
            process_inbox = st.checkbox("📥 Caixa de Entrada", value=True)
            process_sent = st.checkbox("📤 Itens Enviados", value=True)
            manual_mailboxes = None
        else:
            st.info("💡 Clique em 'Testar Conexão' para ver as caixas disponíveis")
            process_inbox = False
            process_sent = False
            
            manual_mailboxes_input = st.text_area(
                "Caixas de correio (uma por linha):",
                value="INBOX\nSent",
                help="Digite o nome exato de cada caixa, uma por linha",
                height=100
            )
            manual_mailboxes = [m.strip() for m in manual_mailboxes_input.split('\n') if m.strip()]
        
        st.markdown("---")
        
        # Informações
        with st.expander("ℹ️ Ajuda - Gmail"):
            st.markdown("""
            **Para usar com Gmail:**
            1. Ative a verificação em 2 etapas
            2. Gere uma senha de aplicativo em:
               [myaccount.google.com/apppasswords](https://myaccount.google.com/apppasswords)
            3. Use essa senha aqui (16 caracteres)
            """)
        
        with st.expander("🏢 Ajuda - Email Corporativo"):
            st.markdown("""
            **Para emails corporativos (Outlook/Exchange):**
            
            **1. Encontre o servidor IMAP:**
            - Outlook Desktop: Arquivo → Configurações da Conta → Ver configurações
            - Ou pergunte ao suporte de TI da empresa
            
            **2. Formatos comuns:**
            - Exchange/Office 365: `outlook.office365.com`
            - Domínio próprio: `mail.suaempresa.com` ou `imap.suaempresa.com`
            
            **3. Credenciais:**
            - Use o MESMO email e senha do Outlook
            - Alguns servidores exigem: `DOMINIO\\usuario`
            
            **4. Portas comuns:**
            - 993 (IMAP com SSL) - mais comum
            - 143 (IMAP sem SSL)
            
            **5. Problemas comuns:**
            - IMAP pode estar desabilitado (peça ao TI para ativar)
            - Firewall corporativo pode bloquear
            - Alguns servidores Exchange não suportam IMAP
            """)
        
        st.markdown("---")
        
        col1, col2 = st.columns(2)
        
        with col1:
            test_button = st.button("🔍 Testar Conexão", use_container_width=True)
        
        with col2:
            extract_button = st.button("🚀 Extrair Contatos", type="primary", use_container_width=True)
    
    # Área principal
    
    # Define porta padrão se não foi definida
    if 'imap_port' not in locals():
        imap_port = 993
    
    # Teste de conexão
    if test_button:
        if not email_address or not password:
            st.error("⚠️ Por favor, preencha o email e senha!")
        elif not imap_server:
            st.error("⚠️ Por favor, selecione um servidor IMAP!")
        else:
            with st.spinner(f"🔄 Testando conexão com {imap_server}:{imap_port}..."):
                extractor = EmailExtractorStreamlit(email_address, password, imap_server, imap_port)
                success, message = extractor.connect()
                
                if success:
                    st.success(message)
                    
                    # Lista as caixas disponíveis
                    st.markdown("---")
                    st.subheader("📁 Caixas de Correio Disponíveis:")
                    
                    with st.spinner("🔍 Listando caixas..."):
                        list_success, mailboxes_raw = extractor.list_mailboxes()
                        
                        if list_success and mailboxes_raw:
                            st.success(f"✓ Encontradas {len(mailboxes_raw)} caixas de correio")
                            
                            # Processa e exibe as caixas
                            mailbox_names = []
                            for mb in mailboxes_raw:
                                # Extrai o nome da caixa
                                if '"' in mb:
                                    name = mb.split('"')[-2]
                                else:
                                    parts = mb.split()
                                    name = parts[-1] if parts else mb
                                
                                if name and name not in mailbox_names:
                                    mailbox_names.append(name)
                            
                            # Exibe em colunas
                            cols = st.columns(3)
                            for i, name in enumerate(sorted(mailbox_names)):
                                with cols[i % 3]:
                                    # Destaca caixas importantes
                                    if name.upper() == 'INBOX':
                                        st.markdown(f"📥 **`{name}`**")
                                    elif any(x in name.upper() for x in ['SENT', 'ENVIADO']):
                                        st.markdown(f"📤 **`{name}`**")
                                    else:
                                        st.markdown(f"📂 `{name}`")
                            
                            st.info("💡 Copie os nomes exatos das caixas que deseja processar")
                        else:
                            st.warning("⚠️ Não foi possível listar as caixas de correio")
                    
                    st.info("✅ Tudo pronto! Clique em 'Extrair Contatos' para começar.")
                    extractor.disconnect()
                else:
                    st.error(message)
    
    # Extração de contatos
    if extract_button:
        if not email_address or not password:
            st.error("⚠️ Por favor, preencha o email e senha!")
            st.stop()
        
        if not imap_server:
            st.error("⚠️ Por favor, selecione um servidor IMAP!")
            st.stop()
        
        # Verifica se tem caixas selecionadas
        has_mailboxes = False
        if 'manual_mailboxes' in locals() and manual_mailboxes:
            has_mailboxes = True
        elif ('process_inbox' in locals() and process_inbox) or ('process_sent' in locals() and process_sent):
            has_mailboxes = True
        
        if not has_mailboxes:
            st.error("⚠️ Selecione pelo menos uma caixa de correio!")
            st.stop()
        
        # Cria o extrator
        extractor = EmailExtractorStreamlit(email_address, password, imap_server, imap_port)
        
        # Status da conexão
        status_placeholder = st.empty()
        status_placeholder.info("🔄 Conectando ao servidor...")
        
        success, message = extractor.connect()
        
        if not success:
            status_placeholder.error(message)
            return
        
        status_placeholder.success(message)
        
        # Determina as caixas de correio
        if manual_mailboxes:
            mailboxes = manual_mailboxes
        else:
            mailboxes = []
            if process_inbox:
                mailboxes.append('INBOX')
            
            if process_sent:
                # Lista todas as caixas disponíveis para encontrar a caixa de enviados
                status_placeholder.info("🔍 Detectando caixas de correio disponíveis...")
                success, available_mailboxes = extractor.list_mailboxes()
                
                sent_folder = None
                if success:
                    # Procura pela caixa de enviados
                    sent_patterns = ['Sent', 'SENT', 'Sent Mail', 'Sent Items', 'Itens Enviados', 
                                    'Enviados', '[Gmail]/Sent Mail', 'INBOX.Sent', 'INBOX/Sent']
                    
                    for pattern in sent_patterns:
                        for mailbox in available_mailboxes:
                            if pattern.lower() in mailbox.lower():
                                # Extrai o nome da caixa (remove prefixos)
                                if '"' in mailbox:
                                    sent_folder = mailbox.split('"')[-2]
                                else:
                                    parts = mailbox.split()
                                    sent_folder = parts[-1] if parts else None
                                
                                if sent_folder:
                                    break
                        if sent_folder:
                            break
                
                if sent_folder:
                    mailboxes.append(sent_folder)
                    st.info(f"📤 Caixa de enviados detectada: `{sent_folder}`")
                else:
                    # Fallback para padrões comuns
                    if 'gmail' in imap_server.lower():
                        mailboxes.append('[Gmail]/Sent Mail')
                    elif 'outlook' in imap_server.lower() or 'office365' in imap_server.lower():
                        mailboxes.append('Sent Items')
                    else:
                        mailboxes.append('Sent')
                    
                    st.warning(f"⚠️ Não foi possível detectar automaticamente a caixa de enviados. Tentando: `{mailboxes[-1]}`")
        
        # Barra de progresso
        progress_bar = st.progress(0)
        status_text = st.empty()
        
        # Processa cada caixa
        for mailbox in mailboxes:
            success, message = extractor.process_mailbox(mailbox, progress_bar, status_text)
            if success:
                st.success(message)
            else:
                st.error(message)
        
        # Desconecta
        extractor.disconnect()
        
        # Limpa status
        progress_bar.empty()
        status_text.empty()
        
        # Resultados
        if len(extractor.contacts) == 0:
            st.warning("⚠️ Nenhum contato encontrado!")
            st.stop()
        
        st.markdown("---")
        st.success(f"✅ Extração concluída! **{len(extractor.contacts)}** contatos únicos encontrados (sem duplicatas).")
        
        # Debug: Mostra info sobre deduplicate
        st.caption(f"ℹ️ Sistema de deduplicação ativo: Emails normalizados (lowercase) e comparados como chave única.")
        
        # Estatísticas
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.metric("📊 Total de Contatos", len(extractor.contacts))
        
        with col2:
            total_interactions = sum(c['count'] for c in extractor.contacts.values())
            st.metric("💬 Total de Interações", total_interactions)
        
        with col3:
            avg_interactions = total_interactions / len(extractor.contacts)
            st.metric("📈 Média por Contato", f"{avg_interactions:.1f}")
        
        st.markdown("---")
        
        # Tabela de contatos
        st.subheader("👥 Contatos Extraídos")
        
        df = extractor.get_contacts_dataframe()
        
        # Filtros
        col1, col2 = st.columns([2, 1])
        
        with col1:
            search = st.text_input("🔍 Buscar contato", placeholder="Digite nome ou email...")
        
        with col2:
            min_freq = st.number_input("Frequência mínima", min_value=1, value=1)
        
        # Aplica filtros
        if search:
            df = df[
                df['Email'].str.contains(search, case=False, na=False) |
                df['Nome'].str.contains(search, case=False, na=False)
            ]
        
        df = df[df['Frequência'] >= min_freq]
        
        # Mostra tabela
        st.dataframe(
            df,
            use_container_width=True,
            height=400,
            hide_index=True
        )
        
        st.caption(f"Mostrando {len(df)} de {len(extractor.contacts)} contatos")
        
        # Botões de download
        st.markdown("---")
        st.subheader("💾 Download")
        
        col1, col2 = st.columns(2)
        
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        
        with col1:
            # CSV
            csv_data = df.to_csv(index=False, encoding='utf-8-sig')
            st.download_button(
                label="📄 Download CSV",
                data=csv_data,
                file_name=f"contatos_email_{timestamp}.csv",
                mime="text/csv",
                use_container_width=True
            )
        
        with col2:
            # Excel
            excel_data = extractor.create_excel_file()
            st.download_button(
                label="📊 Download Excel",
                data=excel_data,
                file_name=f"contatos_email_{timestamp}.xlsx",
                mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
                use_container_width=True
            )
        
        # Gráficos
        st.markdown("---")
        st.subheader("📈 Análises")
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("**Top 10 Contatos Mais Frequentes**")
            top_10 = df.head(10)
            st.bar_chart(top_10.set_index('Email')['Frequência'])
        
        with col2:
            st.markdown("**Distribuição por Origem**")
            
            # Conta origens
            from_count = sum(1 for c in extractor.contacts.values() if 'From' in c['sources'])
            to_count = sum(1 for c in extractor.contacts.values() if 'To' in c['sources'])
            cc_count = sum(1 for c in extractor.contacts.values() if 'Cc' in c['sources'])
            
            origin_data = pd.DataFrame({
                'Origem': ['From (Remetente)', 'To (Destinatário)', 'Cc (Cópia)'],
                'Quantidade': [from_count, to_count, cc_count]
            })
            
            st.bar_chart(origin_data.set_index('Origem')['Quantidade'])
    
    else:
        # Tela inicial
        st.info("👈 Configure as opções na barra lateral e clique em **Extrair Contatos**")
        
        # Instruções
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("""
            ### 🎯 Como usar:
            
            1. **Configure suas credenciais** na barra lateral
            2. **Selecione o servidor IMAP** (Gmail, Outlook, etc.)
            3. **Escolha as caixas** a processar (entrada/saída)
            4. **Clique em Extrair Contatos**
            5. **Baixe os resultados** em CSV ou Excel
            """)
        
        with col2:
            st.markdown("""
            ### ✨ Funcionalidades:
            
            - ✅ Remove automaticamente duplicatas
            - 📊 Conta frequência de interações
            - 🔍 Busca e filtra contatos
            - 📈 Gráficos e estatísticas
            - 💾 Exporta para CSV e Excel
            - 🎨 Interface amigável e intuitiva
            """)


if __name__ == "__main__":
    main()
