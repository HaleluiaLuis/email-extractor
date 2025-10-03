#!/usr/bin/env python3
"""
Script para extrair contatos de email de caixas de entrada e saída
Remove duplicatas e exporta para CSV e Excel
"""

import imaplib
import email
from email.header import decode_header
import re
import csv
from datetime import datetime
import openpyxl
from openpyxl.styles import Font, PatternFill
import getpass
from collections import defaultdict


class EmailExtractor:
    def __init__(self, email_address, password, imap_server='imap.gmail.com'):
        """
        Inicializa o extrator de emails
        
        Args:
            email_address: Endereço de email
            password: Senha ou senha de aplicativo
            imap_server: Servidor IMAP (padrão: Gmail)
        """
        self.email_address = email_address
        self.password = password
        self.imap_server = imap_server
        self.contacts = {}  # Dicionário para evitar duplicatas
        
    def connect(self):
        """Conecta ao servidor IMAP"""
        try:
            self.mail = imaplib.IMAP4_SSL(self.imap_server)
            self.mail.login(self.email_address, self.password)
            print(f"✓ Conectado com sucesso a {self.email_address}")
            return True
        except Exception as e:
            print(f"✗ Erro ao conectar: {str(e)}")
            return False
    
    def extract_email_address(self, text):
        """Extrai endereços de email de um texto"""
        if not text:
            return []
        
        # Padrão para encontrar emails
        email_pattern = r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b'
        emails = re.findall(email_pattern, str(text))
        return emails
    
    def extract_name(self, header):
        """Extrai o nome do cabeçalho do email"""
        if not header:
            return ""
        
        # Decodifica o cabeçalho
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
        
        # Remove o email do nome se presente
        name = re.sub(r'<.*?>', '', name).strip()
        return name
    
    def process_mailbox(self, mailbox='INBOX'):
        """
        Processa uma caixa de correio e extrai contatos
        
        Args:
            mailbox: Nome da caixa de correio (INBOX, Sent, etc.)
        """
        try:
            self.mail.select(mailbox)
            print(f"\n→ Processando caixa: {mailbox}")
            
            # Busca todos os emails
            status, messages = self.mail.search(None, 'ALL')
            
            if status != 'OK':
                print(f"  ✗ Não foi possível acessar {mailbox}")
                return
            
            email_ids = messages[0].split()
            total = len(email_ids)
            print(f"  Encontrados {total} emails")
            
            # Processa cada email
            for i, email_id in enumerate(email_ids, 1):
                if i % 50 == 0 or i == total:
                    print(f"  Processando: {i}/{total}", end='\r')
                
                try:
                    status, msg_data = self.mail.fetch(email_id, '(RFC822)')
                    
                    if status != 'OK':
                        continue
                    
                    # Parse do email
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
            
            print(f"\n  ✓ Caixa {mailbox} processada")
            
        except Exception as e:
            print(f"  ✗ Erro ao processar {mailbox}: {str(e)}")
    
    def add_contact(self, email_addr, name, source):
        """
        Adiciona um contato ao dicionário (evita duplicatas)
        
        Args:
            email_addr: Endereço de email
            name: Nome do contato
            source: Origem (From, To, Cc)
        """
        email_addr = email_addr.lower().strip()
        
        # Ignora emails inválidos ou muito curtos
        if len(email_addr) < 5 or '@' not in email_addr:
            return
        
        # Se o email já existe, atualiza informações
        if email_addr in self.contacts:
            existing = self.contacts[email_addr]
            
            # Atualiza o nome se o novo for mais completo
            if len(name) > len(existing['name']):
                existing['name'] = name
            
            # Incrementa contador
            existing['count'] += 1
            
            # Adiciona fonte se não existir
            if source not in existing['sources']:
                existing['sources'].append(source)
        else:
            # Adiciona novo contato
            self.contacts[email_addr] = {
                'email': email_addr,
                'name': name or 'Sem nome',
                'count': 1,
                'sources': [source]
            }
    
    def export_to_csv(self, filename='contatos_email.csv'):
        """Exporta contatos para arquivo CSV"""
        try:
            with open(filename, 'w', newline='', encoding='utf-8-sig') as csvfile:
                fieldnames = ['Email', 'Nome', 'Frequência', 'Origem']
                writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
                
                writer.writeheader()
                
                # Ordena por frequência (mais frequentes primeiro)
                sorted_contacts = sorted(
                    self.contacts.values(),
                    key=lambda x: x['count'],
                    reverse=True
                )
                
                for contact in sorted_contacts:
                    writer.writerow({
                        'Email': contact['email'],
                        'Nome': contact['name'],
                        'Frequência': contact['count'],
                        'Origem': ', '.join(contact['sources'])
                    })
            
            print(f"\n✓ Arquivo CSV criado: {filename}")
            return True
            
        except Exception as e:
            print(f"\n✗ Erro ao criar CSV: {str(e)}")
            return False
    
    def export_to_excel(self, filename='contatos_email.xlsx'):
        """Exporta contatos para arquivo Excel"""
        try:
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
            
            # Ordena por frequência
            sorted_contacts = sorted(
                self.contacts.values(),
                key=lambda x: x['count'],
                reverse=True
            )
            
            # Dados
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
            
            # Salva o arquivo
            workbook.save(filename)
            print(f"✓ Arquivo Excel criado: {filename}")
            return True
            
        except Exception as e:
            print(f"✗ Erro ao criar Excel: {str(e)}")
            return False
    
    def disconnect(self):
        """Desconecta do servidor"""
        try:
            self.mail.close()
            self.mail.logout()
            print("\n✓ Desconectado com sucesso")
        except:
            pass
    
    def run(self, mailboxes=['INBOX', '[Gmail]/Sent Mail']):
        """
        Executa o processo completo de extração
        
        Args:
            mailboxes: Lista de caixas de correio para processar
        """
        if not self.connect():
            return False
        
        try:
            # Processa cada caixa de correio
            for mailbox in mailboxes:
                self.process_mailbox(mailbox)
            
            print(f"\n" + "="*50)
            print(f"Total de contatos únicos encontrados: {len(self.contacts)}")
            print("="*50)
            
            # Exporta para CSV e Excel
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            csv_filename = f"contatos_email_{timestamp}.csv"
            excel_filename = f"contatos_email_{timestamp}.xlsx"
            
            self.export_to_csv(csv_filename)
            self.export_to_excel(excel_filename)
            
            return True
            
        finally:
            self.disconnect()


def main():
    """Função principal"""
    print("="*50)
    print("  EXTRATOR DE CONTATOS DE EMAIL")
    print("="*50)
    
    # Solicita credenciais
    email_address = input("\nEndereço de email: ").strip()
    password = getpass.getpass("Senha (ou senha de aplicativo): ")
    
    # Pergunta sobre o servidor IMAP
    print("\nServidores IMAP comuns:")
    print("1. Gmail (imap.gmail.com)")
    print("2. Outlook/Hotmail (outlook.office365.com)")
    print("3. Yahoo (imap.mail.yahoo.com)")
    print("4. Outro")
    
    choice = input("\nEscolha o servidor (1-4): ").strip()
    
    imap_servers = {
        '1': 'imap.gmail.com',
        '2': 'outlook.office365.com',
        '3': 'imap.mail.yahoo.com'
    }
    
    if choice in imap_servers:
        imap_server = imap_servers[choice]
    else:
        imap_server = input("Digite o servidor IMAP: ").strip()
    
    # Pergunta sobre as caixas de correio
    print("\nCaixas de correio para processar:")
    print("1. Apenas Caixa de Entrada")
    print("2. Apenas Itens Enviados")
    print("3. Ambas (Entrada e Saída)")
    
    mailbox_choice = input("\nEscolha (1-3): ").strip()
    
    if mailbox_choice == '1':
        mailboxes = ['INBOX']
    elif mailbox_choice == '2':
        if 'gmail' in imap_server:
            mailboxes = ['[Gmail]/Sent Mail']
        else:
            mailboxes = ['Sent']
    else:
        if 'gmail' in imap_server:
            mailboxes = ['INBOX', '[Gmail]/Sent Mail']
        else:
            mailboxes = ['INBOX', 'Sent']
    
    print("\n" + "="*50)
    print("Iniciando extração...")
    print("="*50)
    
    # Cria extrator e executa
    extractor = EmailExtractor(email_address, password, imap_server)
    extractor.run(mailboxes)
    
    print("\n✓ Processo concluído!")


if __name__ == "__main__":
    main()
