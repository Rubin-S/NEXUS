"""
Email Service - Business logic for email operations.
Transforms and processes email data between Gmail API and application.
"""

import base64
import re
from datetime import datetime
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from typing import Dict, List, Optional, Any

from ..core import get_logger, ValidationException
from ..models.email import Email, EmailAddress, EmailCreate, EmailAnalysis
from .gmail_service import get_gmail_service
from .ai_service import get_ai_service

logger = get_logger(__name__)


class EmailService:
    """Service for email business logic and transformations."""
    
    def __init__(self):
        """Initialize email service."""
        self.gmail_service = get_gmail_service()
        self.ai_service = get_ai_service()
        logger.info("EmailService initialized")
    
    def _parse_email_address(self, address_str: str) -> EmailAddress:
        """
        Parse email address string into EmailAddress model.
        
        Args:
            address_str: Email address string (e.g., "John Doe <john@example.com>")
            
        Returns:
            EmailAddress model
        """
        # Match "Name <email>" format
        match = re.match(r'^(.*?)<(.+?)>$', address_str.strip())
        if match:
            name = match.group(1).strip().strip('"')
            email = match.group(2).strip()
            return EmailAddress(email=email, name=name or None)
        
        # Just email address
        return EmailAddress(email=address_str.strip())
    
    def _extract_email_body(self, payload: Dict[str, Any]) -> str:
        """
        Extract email body from Gmail API payload.
        Prefers HTML over plain text for better rendering.
        
        Args:
            payload: Gmail message payload
            
        Returns:
            Email body (HTML or plain text)
        """
        try:
            html_body = None
            plain_body = None
            
            # Direct body
            if 'body' in payload and 'data' in payload['body']:
                body_data = base64.urlsafe_b64decode(payload['body']['data']).decode('utf-8', errors='ignore')
                mime_type = payload.get('mimeType', '')
                if 'html' in mime_type:
                    return body_data  # Return HTML as-is
                return body_data
            
            # Multipart - collect both HTML and plain text
            if 'parts' in payload:
                for part in payload['parts']:
                    if part.get('mimeType') == 'text/html' and 'data' in part['body']:
                        html_body = base64.urlsafe_b64decode(part['body']['data']).decode('utf-8', errors='ignore')
                    elif part.get('mimeType') == 'text/plain' and 'data' in part['body']:
                        plain_body = base64.urlsafe_b64decode(part['body']['data']).decode('utf-8', errors='ignore')
                    elif 'parts' in part:  # Nested parts
                        result = self._extract_email_body(part)
                        if result:
                            if '<html' in result.lower() or '<body' in result.lower():
                                html_body = result
                            else:
                                plain_body = result
            
            # Prefer HTML over plain text (better formatting)
            if html_body:
                return html_body
            if plain_body:
                return plain_body
            
            return ""
        except Exception as e:
            logger.warning(f"Failed to extract email body: {e}")
            return ""
    
    def _get_header_value(self, headers: List[Dict], name: str) -> Optional[str]:
        """
        Get header value by name.
        
        Args:
            headers: List of header dicts
            name: Header name
            
        Returns:
            Header value or None
        """
        for header in headers:
            if header.get('name', '').lower() == name.lower():
                return header.get('value')
        return None
    
    def transform_gmail_message(self, msg: Dict[str, Any]) -> Email:
        """
        Transform Gmail API message to Email model.
        
        Args:
            msg: Gmail API message dict
            
        Returns:
            Email model
        """
        headers = msg.get('payload', {}).get('headers', [])
        
        # Extract headers
        subject = self._get_header_value(headers, 'Subject') or '(No Subject)'
        from_str = self._get_header_value(headers, 'From') or ''
        to_str = self._get_header_value(headers, 'To') or ''
        cc_str = self._get_header_value(headers, 'Cc')
        bcc_str = self._get_header_value(headers, 'Bcc')
        date_str = self._get_header_value(headers, 'Date')
        
        # Parse addresses
        from_addr = self._parse_email_address(from_str) if from_str else EmailAddress(email="unknown")
        to_addrs = [self._parse_email_address(addr.strip()) for addr in to_str.split(',') if addr.strip()]
        cc_addrs = [self._parse_email_address(addr.strip()) for addr in cc_str.split(',')] if cc_str else None
        bcc_addrs = [self._parse_email_address(addr.strip()) for addr in bcc_str.split(',')] if bcc_str else None
        
        # Extract body
        body = self._extract_email_body(msg.get('payload', {}))
        snippet = msg.get('snippet', '')
        
        # Parse labels
        label_ids = msg.get('labelIds', [])
        is_unread = 'UNREAD' in label_ids
        is_starred = 'STARRED' in label_ids
        
        # Parse date
        timestamp = int(msg.get('internalDate', 0)) / 1000
        date = datetime.fromtimestamp(timestamp) if timestamp > 0 else datetime.now()
        
        # Format for Email model (expects strings, not objects)
        from_str_formatted = from_addr.email if from_addr else "unknown"
        to_str_formatted = ", ".join([addr.email for addr in to_addrs]) if to_addrs else ""
        date_str_formatted = date.strftime("%Y-%m-%d %H:%M:%S") if date else ""
        
        return Email(
            id=msg['id'],
            thread_id=msg.get('threadId'),
            subject=subject,
            from_=from_str_formatted,
            to=to_str_formatted,
            date=date_str_formatted,
            body=body or None,
            snippet=snippet,
            labels=label_ids,
            is_read=not is_unread,
            is_starred=is_starred,
            has_attachments='attachment' in str(msg.get('payload', {})).lower()
        )
    
    def get_email_by_id(self, email_id: str) -> Email:
        """
        Get email by ID.
        
        Args:
            email_id: Email ID
            
        Returns:
            Email model
        """
        logger.info(f"Fetching email: {email_id}")
        msg = self.gmail_service.get_message(email_id)
        return self.transform_gmail_message(msg)
    
    def list_emails(
        self,
        max_results: int = 20,
        page_token: Optional[str] = None,
        query: Optional[str] = None,
        label_ids: Optional[List[str]] = None
    ) -> tuple[List[Email], Optional[str]]:
        """
        List emails with filters.
        
        Args:
            max_results: Maximum results to return
            page_token: Pagination token
            query: Gmail search query
            label_ids: Label IDs to filter
            
        Returns:
            Tuple of (emails, next_page_token)
        """
        logger.info(f"Listing emails: max={max_results}, query={query}")
        
        result = self.gmail_service.list_messages(
            max_results=max_results,
            page_token=page_token,
            query=query,
            label_ids=label_ids
        )
        
        # Extract message IDs and next_token from result dict
        message_list = result.get('messages', [])
        next_token = result.get('next_page_token')
        
        # Fetch full message data for each message ID
        emails = []
        for msg_summary in message_list:
            try:
                # Get full message with body content
                full_msg = self.gmail_service.get_message(msg_summary['id'], format='full')
                email = self.transform_gmail_message(full_msg)
                emails.append(email)
            except Exception as e:
                logger.error(f"Failed to fetch message {msg_summary['id']}: {e}")
                # Skip this message and continue
                continue
        
        logger.info(f"Retrieved {len(emails)} emails")
        return emails, next_token
    
    def send_email(self, email_data: EmailCreate) -> str:
        """
        Send an email.
        
        Args:
            email_data: Email creation data
            
        Returns:
            Sent message ID
        """
        logger.info(f"Sending email: {email_data.subject}")
        
        # Validate
        if not email_data.to:
            raise ValidationException("At least one recipient required")
        
        # Build recipients
        to_addrs = [addr.email if isinstance(addr, EmailAddress) else addr for addr in email_data.to]
        cc_addrs = [addr.email if isinstance(addr, EmailAddress) else addr for addr in email_data.cc] if email_data.cc else None
        bcc_addrs = [addr.email if isinstance(addr, EmailAddress) else addr for addr in email_data.bcc] if email_data.bcc else None
        
        # Send via Gmail service
        message_id = self.gmail_service.send_message(
            to=to_addrs,
            subject=email_data.subject,
            body=email_data.body,
            cc=cc_addrs,
            bcc=bcc_addrs,
            thread_id=email_data.thread_id
        )
        
        logger.info(f"Email sent: {message_id}")
        return message_id
    
    def mark_as_read(self, email_id: str) -> None:
        """Mark email as read."""
        logger.info(f"Marking as read: {email_id}")
        self.gmail_service.modify_labels(email_id, remove_labels=['UNREAD'])
    
    def mark_as_unread(self, email_id: str) -> None:
        """Mark email as unread."""
        logger.info(f"Marking as unread: {email_id}")
        self.gmail_service.modify_labels(email_id, add_labels=['UNREAD'])
    
    def star_email(self, email_id: str) -> None:
        """Star an email."""
        logger.info(f"Starring email: {email_id}")
        self.gmail_service.modify_labels(email_id, add_labels=['STARRED'])
    
    def unstar_email(self, email_id: str) -> None:
        """Unstar an email."""
        logger.info(f"Unstarring email: {email_id}")
        self.gmail_service.modify_labels(email_id, remove_labels=['STARRED'])
    
    def archive_email(self, email_id: str) -> None:
        """Archive an email (remove from inbox)."""
        logger.info(f"Archiving email: {email_id}")
        self.gmail_service.modify_labels(email_id, remove_labels=['INBOX'])
    
    def trash_email(self, email_id: str) -> None:
        """Move email to trash."""
        logger.info(f"Trashing email: {email_id}")
        self.gmail_service.modify_labels(email_id, add_labels=['TRASH'])
    
    def add_label(self, email_id: str, label_id: str) -> None:
        """Add a label to an email."""
        logger.info(f"Adding label {label_id} to email: {email_id}")
        self.gmail_service.modify_labels(email_id, add_labels=[label_id])
    
    def remove_label(self, email_id: str, label_id: str) -> None:
        """Remove a label from an email."""
        logger.info(f"Removing label {label_id} from email: {email_id}")
        self.gmail_service.modify_labels(email_id, remove_labels=[label_id])
    
    def analyze_email(self, email_id: str) -> EmailAnalysis:
        """
        Analyze email with AI.
        
        Args:
            email_id: Email ID
            
        Returns:
            Email analysis
        """
        logger.info(f"Analyzing email: {email_id}")
        
        email = self.get_email_by_id(email_id)
        
        # Prepare for AI
        email_dict = {
            'subject': email.subject,
            'body': email.body or email.snippet,
            'from': email.from_.email
        }
        
        # Get AI analysis
        analysis = self.ai_service.summarize_email(email_dict)
        
        return EmailAnalysis(
            email_id=email_id,
            summary=analysis.get('summary', ''),
            key_points=analysis.get('key_points', []),
            sentiment=analysis.get('sentiment', 'neutral'),
            urgency=analysis.get('urgency', 'medium'),
            action_required=analysis.get('action_required', False),
            category=analysis.get('category', 'other')
        )
    
    def search_emails(
        self,
        query: str,
        max_results: int = 50
    ) -> List[Email]:
        """
        Search emails by query.
        
        Args:
            query: Search query (Gmail syntax)
            max_results: Maximum results
            
        Returns:
            List of matching emails
        """
        logger.info(f"Searching emails: {query}")
        emails, _ = self.list_emails(max_results=max_results, query=query)
        return emails


# Singleton instance
_email_service: Optional[EmailService] = None


def get_email_service() -> EmailService:
    """
    Get singleton instance of EmailService.
    
    Returns:
        EmailService instance
    """
    global _email_service
    if _email_service is None:
        _email_service = EmailService()
    return _email_service
