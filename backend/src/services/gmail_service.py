"""
Gmail API Service - Handles all Gmail API interactions.
Clean separation between API calls and business logic.
"""

import os
import json
import base64
from typing import Optional, List, Dict, Any
from email.mime.text import MIMEText

from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import Flow
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError

from ..core import get_logger, GmailAPIException, NotFoundException
from ..core.config import settings

logger = get_logger(__name__)


class GmailService:
    """Service for Gmail API operations with proper error handling."""
    
    def __init__(self):
        """Initialize Gmail service."""
        self.scopes = settings.GMAIL_SCOPES
        self.credentials_file = settings.GMAIL_CREDENTIALS_FILE
        self.token_file = settings.GMAIL_TOKEN_FILE
        self._service = None
        logger.info("GmailService initialized")
    
    def _get_credentials(self) -> Optional[Credentials]:
        """
        Get valid Gmail API credentials.
        
        Returns:
            Credentials object or None if not authenticated
        """
        creds = None
        
        # Check if token file exists and is valid
        if os.path.exists(self.token_file):
            try:
                if os.path.getsize(self.token_file) > 0:
                    creds = Credentials.from_authorized_user_file(
                        self.token_file,
                        self.scopes
                    )
                    logger.debug("Loaded credentials from token file")
            except (json.JSONDecodeError, ValueError) as e:
                logger.warning(f"Token file corrupted, deleting: {e}")
                os.remove(self.token_file)
                return None
        
        # Refresh expired credentials
        if creds and creds.expired and creds.refresh_token:
            try:
                creds.refresh(Request())
                self._save_credentials(creds)
                logger.info("Credentials refreshed successfully")
            except Exception as e:
                logger.error(f"Failed to refresh credentials: {e}")
                return None
        
        return creds if creds and creds.valid else None
    
    def _save_credentials(self, creds: Credentials) -> None:
        """Save credentials to file."""
        try:
            with open(self.token_file, 'w') as token:
                token.write(creds.to_json())
            logger.info(f"Credentials saved to {self.token_file}")
        except Exception as e:
            logger.error(f"Failed to save credentials: {e}")
            raise GmailAPIException(f"Failed to save credentials: {str(e)}")
    
    def get_service(self):
        """
        Get authenticated Gmail service instance.
        
        Returns:
            Gmail service object
            
        Raises:
            GmailAPIException: If not authenticated
        """
        if not self._service:
            creds = self._get_credentials()
            if not creds:
                raise GmailAPIException("Not authenticated. Please authenticate first.")
            
            try:
                self._service = build('gmail', 'v1', credentials=creds)
                logger.info("Gmail service built successfully")
            except Exception as e:
                logger.error(f"Failed to build Gmail service: {e}")
                raise GmailAPIException(f"Failed to connect to Gmail API: {str(e)}")
        
        return self._service
    
    def generate_auth_url(self, redirect_uri: str) -> Dict[str, str]:
        """
        Generate OAuth URL for user authorization.
        
        Args:
            redirect_uri: OAuth callback URL
            
        Returns:
            Dict with auth_url and state
        """
        try:
            flow = Flow.from_client_secrets_file(
                self.credentials_file,
                scopes=self.scopes,
                redirect_uri=redirect_uri
            )
            
            auth_url, state = flow.authorization_url(
                access_type='offline',
                include_granted_scopes='true',
                prompt='consent'
            )
            
            logger.info("Generated auth URL successfully")
            return {"auth_url": auth_url, "state": state}
        except Exception as e:
            logger.error(f"Failed to generate auth URL: {e}")
            raise GmailAPIException(f"Auth URL generation failed: {str(e)}")
    
    def handle_oauth_callback(
        self,
        code: str,
        state: str,
        redirect_uri: str
    ) -> Credentials:
        """
        Handle OAuth callback and save credentials.
        
        Args:
            code: Authorization code from OAuth
            state: State parameter from OAuth
            redirect_uri: OAuth callback URL
            
        Returns:
            Credentials object
        """
        try:
            flow = Flow.from_client_secrets_file(
                self.credentials_file,
                scopes=self.scopes,
                redirect_uri=redirect_uri,
                state=state
            )
            
            flow.fetch_token(code=code)
            creds = flow.credentials
            
            self._save_credentials(creds)
            self._service = None  # Reset service to use new credentials
            
            logger.info("OAuth callback handled successfully")
            return creds
        except Exception as e:
            logger.error(f"OAuth callback failed: {e}")
            raise GmailAPIException(f"Auth callback failed: {str(e)}")
    
    def get_user_profile(self) -> Dict[str, Any]:
        """
        Get authenticated user's profile.
        
        Returns:
            User profile data
        """
        try:
            service = self.get_service()
            profile = service.users().getProfile(userId='me').execute()
            
            logger.info(f"Retrieved profile for {profile.get('emailAddress')}")
            return {
                "email": profile.get('emailAddress'),
                "total_messages": profile.get('messagesTotal'),
                "threads_total": profile.get('threadsTotal')
            }
        except HttpError as e:
            logger.error(f"Gmail API error getting profile: {e}")
            raise GmailAPIException(f"Failed to get user profile: {str(e)}")
    
    def is_authenticated(self) -> bool:
        """Check if user has valid credentials."""
        if not os.path.exists(self.token_file):
            return False
        if os.path.getsize(self.token_file) == 0:
            return False
        
        creds = self._get_credentials()
        return creds is not None
    
    def list_messages(
        self,
        max_results: int = 20,
        page_token: Optional[str] = None,
        query: Optional[str] = None,
        label_ids: Optional[List[str]] = None
    ) -> Dict[str, Any]:
        """
        List messages from Gmail.
        
        Args:
            max_results: Maximum number of messages to return
            page_token: Page token for pagination
            query: Gmail search query
            label_ids: Filter by label IDs
            
        Returns:
            Dict with messages list and next_page_token
        """
        try:
            service = self.get_service()
            
            params = {'userId': 'me', 'maxResults': max_results}
            if page_token:
                params['pageToken'] = page_token
            if query:
                params['q'] = query
            if label_ids:
                params['labelIds'] = label_ids
            
            results = service.users().messages().list(**params).execute()
            
            logger.info(f"Listed {len(results.get('messages', []))} messages")
            return {
                'messages': results.get('messages', []),
                'next_page_token': results.get('nextPageToken'),
                'result_size_estimate': results.get('resultSizeEstimate')
            }
        except HttpError as e:
            logger.error(f"Failed to list messages: {e}")
            raise GmailAPIException(f"Failed to fetch messages: {str(e)}")
    
    def get_message(self, message_id: str, format: str = 'full') -> Dict[str, Any]:
        """
        Get a specific message by ID.
        
        Args:
            message_id: Gmail message ID
            format: Message format (full, metadata, minimal, raw)
            
        Returns:
            Message data
        """
        try:
            service = self.get_service()
            message = service.users().messages().get(
                userId='me',
                id=message_id,
                format=format
            ).execute()
            
            logger.debug(f"Retrieved message {message_id}")
            return message
        except HttpError as e:
            if e.resp.status == 404:
                raise NotFoundException("Message", message_id)
            logger.error(f"Failed to get message {message_id}: {e}")
            raise GmailAPIException(f"Failed to fetch message: {str(e)}")
    
    def send_message(
        self,
        to: str,
        subject: str,
        body: str,
        cc: Optional[List[str]] = None,
        bcc: Optional[List[str]] = None
    ) -> Dict[str, str]:
        """
        Send an email.
        
        Args:
            to: Recipient email address
            subject: Email subject
            body: Email body
            cc: CC recipients
            bcc: BCC recipients
            
        Returns:
            Dict with message ID
        """
        try:
            service = self.get_service()
            
            message = MIMEText(body)
            message['to'] = to
            message['subject'] = subject
            if cc:
                message['cc'] = ', '.join(cc)
            if bcc:
                message['bcc'] = ', '.join(bcc)
            
            raw_message = base64.urlsafe_b64encode(
                message.as_bytes()
            ).decode('utf-8')
            
            sent_message = service.users().messages().send(
                userId='me',
                body={'raw': raw_message}
            ).execute()
            
            logger.info(f"Sent email to {to}, ID: {sent_message['id']}")
            return {'id': sent_message['id']}
        except HttpError as e:
            logger.error(f"Failed to send email: {e}")
            raise GmailAPIException(f"Failed to send email: {str(e)}")
    
    def modify_labels(
        self,
        message_id: str,
        add_labels: Optional[List[str]] = None,
        remove_labels: Optional[List[str]] = None
    ) -> None:
        """
        Modify labels on a message.
        
        Args:
            message_id: Gmail message ID
            add_labels: Labels to add
            remove_labels: Labels to remove
        """
        try:
            service = self.get_service()
            
            body = {}
            if add_labels:
                body['addLabelIds'] = add_labels
            if remove_labels:
                body['removeLabelIds'] = remove_labels
            
            service.users().messages().modify(
                userId='me',
                id=message_id,
                body=body
            ).execute()
            
            logger.info(f"Modified labels on message {message_id}")
        except HttpError as e:
            if e.resp.status == 404:
                raise NotFoundException("Message", message_id)
            logger.error(f"Failed to modify labels: {e}")
            raise GmailAPIException(f"Failed to modify labels: {str(e)}")
    
    def list_labels(self) -> List[Dict[str, Any]]:
        """
        List all Gmail labels.
        
        Returns:
            List of label objects
        """
        try:
            service = self.get_service()
            results = service.users().labels().list(userId='me').execute()
            labels = results.get('labels', [])
            
            logger.info(f"Listed {len(labels)} labels")
            return labels
        except HttpError as e:
            logger.error(f"Failed to list labels: {e}")
            raise GmailAPIException(f"Failed to fetch labels: {str(e)}")
    
    def create_label(
        self,
        name: str,
        label_list_visibility: str = 'labelShow',
        message_list_visibility: str = 'show',
        color_background: Optional[str] = None,
        color_text: Optional[str] = None
    ) -> Dict[str, Any]:
        """
        Create a new Gmail label.
        
        Args:
            name: Label name
            label_list_visibility: Visibility in label list
            message_list_visibility: Visibility in message list
            color_background: Background color
            color_text: Text color
            
        Returns:
            Created label object
        """
        try:
            service = self.get_service()
            
            label_object = {
                'name': name,
                'labelListVisibility': label_list_visibility,
                'messageListVisibility': message_list_visibility
            }
            
            if color_background or color_text:
                label_object['color'] = {}
                if color_background:
                    label_object['color']['backgroundColor'] = color_background
                if color_text:
                    label_object['color']['textColor'] = color_text
            
            created_label = service.users().labels().create(
                userId='me',
                body=label_object
            ).execute()
            
            logger.info(f"Created label '{name}' with ID {created_label['id']}")
            return created_label
        except HttpError as e:
            logger.error(f"Failed to create label: {e}")
            raise GmailAPIException(f"Failed to create label: {str(e)}")
    
    def delete_label(self, label_id: str) -> None:
        """
        Delete a Gmail label.
        
        Args:
            label_id: Label ID to delete
        """
        try:
            service = self.get_service()
            service.users().labels().delete(userId='me', id=label_id).execute()
            
            logger.info(f"Deleted label {label_id}")
        except HttpError as e:
            if e.resp.status == 404:
                raise NotFoundException("Label", label_id)
            logger.error(f"Failed to delete label: {e}")
            raise GmailAPIException(f"Failed to delete label: {str(e)}")
    
    def list_drafts(self, max_results: int = 20) -> List[Dict[str, Any]]:
        """
        List draft messages.
        
        Args:
            max_results: Maximum number of drafts to return
            
        Returns:
            List of draft objects
        """
        try:
            service = self.get_service()
            results = service.users().drafts().list(
                userId='me',
                maxResults=max_results
            ).execute()
            drafts = results.get('drafts', [])
            
            logger.info(f"Listed {len(drafts)} drafts")
            return drafts
        except HttpError as e:
            logger.error(f"Failed to list drafts: {e}")
            raise GmailAPIException(f"Failed to fetch drafts: {str(e)}")
    
    def get_draft(self, draft_id: str) -> Dict[str, Any]:
        """
        Get a specific draft by ID.
        
        Args:
            draft_id: Gmail draft ID
            
        Returns:
            Draft data
        """
        try:
            service = self.get_service()
            draft = service.users().drafts().get(
                userId='me',
                id=draft_id
            ).execute()
            
            logger.debug(f"Retrieved draft {draft_id}")
            return draft
        except HttpError as e:
            if e.resp.status == 404:
                raise NotFoundException("Draft", draft_id)
            logger.error(f"Failed to get draft: {e}")
            raise GmailAPIException(f"Failed to fetch draft: {str(e)}")


# Singleton instance
_gmail_service: Optional[GmailService] = None


def get_gmail_service() -> GmailService:
    """
    Get singleton instance of GmailService.
    
    Returns:
        GmailService instance
    """
    global _gmail_service
    if _gmail_service is None:
        _gmail_service = GmailService()
    return _gmail_service
