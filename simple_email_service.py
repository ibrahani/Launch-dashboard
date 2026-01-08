"""
Simple Email Service for Launch Dashboard
Direct IMAP connection to Outlook.com without requiring Azure app registration
"""

import imaplib
import email
import os
import re
from datetime import datetime, timedelta
from email.header import decode_header

class SimpleEmailService:
    def __init__(self):
        self.email_address = os.getenv('OUTLOOK_EMAIL')
        self.password = os.getenv('OUTLOOK_PASSWORD')  # App password
        self.imap_server = 'outlook.office365.com'
        self.imap_port = 993
        
    def connect(self):
        """Connect to Outlook IMAP server"""
        try:
            mail = imaplib.IMAP4_SSL(self.imap_server, self.imap_port)
            mail.login(self.email_address, self.password)
            return mail
        except Exception as e:
            print(f"Error connecting to email: {e}")
            return None
    
    def decode_mime_words(self, s):
        """Decode MIME encoded words"""
        try:
            decoded_parts = decode_header(s)
            decoded_string = ''
            for part, encoding in decoded_parts:
                if isinstance(part, bytes):
                    decoded_string += part.decode(encoding or 'utf-8')
                else:
                    decoded_string += part
            return decoded_string
        except:
            return str(s)
    
    def search_launch_emails(self, days_back=7, max_results=20):
        """Search for launch-related emails using IMAP"""
        if not self.email_address or not self.password:
            return {
                'emails': [],
                'error': 'Email credentials not configured. Please set OUTLOOK_EMAIL and OUTLOOK_PASSWORD in .env file.',
                'auth_required': True
            }
        
        mail = self.connect()
        if not mail:
            return {
                'emails': [],
                'error': 'Could not connect to Outlook. Check your email and password.',
                'auth_required': True
            }
        
        try:
            # Select inbox
            mail.select('inbox')
            
            # Calculate date range
            since_date = (datetime.now() - timedelta(days=days_back)).strftime('%d-%b-%Y')
            
            # Search for emails with launch-related keywords
            search_terms = [
                'launch announcement',
                'product launch',
                'feature launch',
                'service launch',
                'release announcement',
                'go live',
                'deployment'
            ]
            
            all_emails = []
            
            for term in search_terms:
                # Search in subject and body
                search_criteria = f'(SINCE {since_date} (OR (SUBJECT "{term}") (BODY "{term}")))'
                
                try:
                    status, messages = mail.search(None, search_criteria)
                    if status == 'OK':
                        email_ids = messages[0].split()
                        all_emails.extend(email_ids[-10:])  # Get last 10 for each term
                except:
                    continue
            
            # Remove duplicates and limit results
            unique_emails = list(set(all_emails))[-max_results:]
            
            formatted_emails = []
            
            for email_id in unique_emails:
                try:
                    status, msg_data = mail.fetch(email_id, '(RFC822)')
                    if status != 'OK':
                        continue
                    
                    msg = email.message_from_bytes(msg_data[0][1])
                    
                    # Extract email details
                    subject = self.decode_mime_words(msg.get('Subject', 'No Subject'))
                    from_header = self.decode_mime_words(msg.get('From', 'Unknown'))
                    date_header = msg.get('Date', '')
                    
                    # Parse date
                    try:
                        email_date = email.utils.parsedate_to_datetime(date_header)
                        received_datetime = email_date.isoformat()
                    except:
                        received_datetime = datetime.now().isoformat()
                    
                    # Extract sender name and email
                    from_match = re.match(r'(.*?)\s*<(.+?)>', from_header)
                    if from_match:
                        sender_name = from_match.group(1).strip(' "')
                        sender_email = from_match.group(2)
                    else:
                        sender_name = from_header
                        sender_email = from_header
                    
                    # Get email body preview
                    body_preview = self.get_email_body_preview(msg)
                    
                    # Check for attachments
                    has_attachments = any(part.get_content_disposition() == 'attachment' 
                                        for part in msg.walk())
                    
                    # Determine importance (simple heuristic)
                    importance = 'high' if any(word in subject.lower() for word in 
                                             ['urgent', 'critical', 'important', 'sev-1', 'sev-2']) else 'normal'
                    
                    formatted_emails.append({
                        'id': email_id.decode(),
                        'subject': subject,
                        'from': sender_name,
                        'fromEmail': sender_email,
                        'receivedDateTime': received_datetime,
                        'bodyPreview': body_preview,
                        'importance': importance,
                        'hasAttachments': has_attachments
                    })
                    
                except Exception as e:
                    print(f"Error processing email {email_id}: {e}")
                    continue
            
            # Sort by date (newest first)
            formatted_emails.sort(key=lambda x: x['receivedDateTime'], reverse=True)
            
            mail.logout()
            
            return {
                'emails': formatted_emails,
                'total': len(formatted_emails),
                'error': None,
                'auth_required': False
            }
            
        except Exception as e:
            print(f"Error searching emails: {e}")
            mail.logout()
            return {
                'emails': [],
                'error': f'Error searching emails: {str(e)}',
                'auth_required': False
            }
    
    def get_email_body_preview(self, msg, max_length=150):
        """Extract a preview of the email body"""
        body = ""
        
        try:
            if msg.is_multipart():
                for part in msg.walk():
                    content_type = part.get_content_type()
                    if content_type == "text/plain":
                        charset = part.get_content_charset() or 'utf-8'
                        body = part.get_payload(decode=True).decode(charset, errors='ignore')
                        break
                    elif content_type == "text/html" and not body:
                        charset = part.get_content_charset() or 'utf-8'
                        html_body = part.get_payload(decode=True).decode(charset, errors='ignore')
                        # Simple HTML tag removal
                        body = re.sub(r'<[^>]+>', ' ', html_body)
            else:
                charset = msg.get_content_charset() or 'utf-8'
                body = msg.get_payload(decode=True).decode(charset, errors='ignore')
        except:
            body = "Could not read email content"
        
        # Clean up the body
        body = ' '.join(body.split())  # Remove extra whitespace
        
        if len(body) > max_length:
            body = body[:max_length] + "..."
        
        return body