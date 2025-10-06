from fastapi import APIRouter, HTTPException, Query
from fastapi.responses import RedirectResponse
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import Flow
from googleapiclient.discovery import build
from typing import List, Optional
import os
import json
import base64
from email.mime.text import MIMEText

router = APIRouter()

# OAuth2 configuration
SCOPES = ['https://www.googleapis.com/auth/gmail.modify']
CREDENTIALS_FILE = 'credentials.json'
TOKEN_FILE = 'token.json'

def get_gmail_service():
    """Get authenticated Gmail service"""
    creds = None
    
    # Check if token file exists and is valid
    if os.path.exists(TOKEN_FILE):
        try:
            # Check if file is not empty
            if os.path.getsize(TOKEN_FILE) > 0:
                creds = Credentials.from_authorized_user_file(TOKEN_FILE, SCOPES)
        except (json.JSONDecodeError, ValueError) as e:
            # Token file is corrupted, delete it
            print(f"Token file corrupted, deleting: {e}")
            os.remove(TOKEN_FILE)
            creds = None
    
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            try:
                creds.refresh(Request())
                # Save refreshed credentials
                with open(TOKEN_FILE, 'w') as token:
                    token.write(creds.to_json())
            except Exception as e:
                print(f"Token refresh failed: {e}")
                return None
        else:
            return None
    
    return build('gmail', 'v1', credentials=creds)

@router.get("/auth/url")
async def get_auth_url():
    """Generate OAuth URL for user authorization"""
    try:
        flow = Flow.from_client_secrets_file(
            CREDENTIALS_FILE,
            scopes=SCOPES,
            redirect_uri='http://localhost:8000/api/gmail/auth/callback'
        )
        
        auth_url, state = flow.authorization_url(
            access_type='offline',
            include_granted_scopes='true',
            prompt='consent'
        )
        
        return {"auth_url": auth_url, "state": state}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Auth URL generation failed: {str(e)}")

@router.get("/auth/callback")
async def auth_callback(code: str, state: str):
    """Handle OAuth callback and save credentials"""
    try:
        flow = Flow.from_client_secrets_file(
            CREDENTIALS_FILE,
            scopes=SCOPES,
            redirect_uri='http://localhost:8000/api/gmail/auth/callback',
            state=state
        )
        
        flow.fetch_token(code=code)
        creds = flow.credentials
        
        # Save credentials with error handling
        try:
            with open(TOKEN_FILE, 'w') as token:
                token.write(creds.to_json())
            print(f"✅ Token saved successfully to {TOKEN_FILE}")
        except Exception as e:
            print(f"❌ Failed to save token: {e}")
            raise HTTPException(status_code=500, detail=f"Failed to save credentials: {str(e)}")
        
        # Redirect to frontend success page
        return RedirectResponse(url="http://localhost:3000/auth/success")
    except Exception as e:
        print(f"❌ Auth callback failed: {e}")
        raise HTTPException(status_code=500, detail=f"Auth callback failed: {str(e)}")

@router.get("/auth/status")
async def auth_status():
    """Check if user is authenticated"""
    # First check if token file exists and is valid
    if not os.path.exists(TOKEN_FILE) or os.path.getsize(TOKEN_FILE) == 0:
        return {"authenticated": False, "message": "No token found"}
    
    try:
        service = get_gmail_service()
        if service:
            try:
                profile = service.users().getProfile(userId='me').execute()
                return {
                    "authenticated": True,
                    "email": profile.get('emailAddress'),
                    "total_messages": profile.get('messagesTotal')
                }
            except Exception as e:
                return {"authenticated": False, "error": f"Gmail API error: {str(e)}"}
        return {"authenticated": False, "message": "Please authenticate"}
    except Exception as e:
        return {"authenticated": False, "error": str(e)}

@router.get("/emails")
async def fetch_emails(
    max_results: int = Query(default=20, le=100),
    page_token: Optional[str] = None,
    query: Optional[str] = None
):
    """Fetch emails from Gmail"""
    service = get_gmail_service()
    if not service:
        raise HTTPException(status_code=401, detail="Not authenticated")
    
    try:
        # Build query
        list_params = {
            'userId': 'me',
            'maxResults': max_results
        }
        if page_token:
            list_params['pageToken'] = page_token
        if query:
            list_params['q'] = query
        
        # Fetch message list
        results = service.users().messages().list(**list_params).execute()
        messages = results.get('messages', [])
        
        # Fetch full message details
        emails = []
        for msg in messages:
            message = service.users().messages().get(
                userId='me',
                id=msg['id'],
                format='full'
            ).execute()
            
            # Parse email
            headers = message['payload']['headers']
            email_data = {
                'id': message['id'],
                'thread_id': message['threadId'],
                'snippet': message['snippet'],
                'from': next((h['value'] for h in headers if h['name'] == 'From'), ''),
                'to': next((h['value'] for h in headers if h['name'] == 'To'), ''),
                'subject': next((h['value'] for h in headers if h['name'] == 'Subject'), ''),
                'date': next((h['value'] for h in headers if h['name'] == 'Date'), ''),
                'labels': message.get('labelIds', []),
            }
            
            # Get body
            if 'parts' in message['payload']:
                for part in message['payload']['parts']:
                    if part['mimeType'] == 'text/plain':
                        body_data = part['body'].get('data', '')
                        email_data['body'] = base64.urlsafe_b64decode(body_data).decode('utf-8')
                        break
            elif 'body' in message['payload']:
                body_data = message['payload']['body'].get('data', '')
                email_data['body'] = base64.urlsafe_b64decode(body_data).decode('utf-8')
            
            emails.append(email_data)
        
        return {
            'emails': emails,
            'next_page_token': results.get('nextPageToken'),
            'result_size_estimate': results.get('resultSizeEstimate')
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to fetch emails: {str(e)}")

@router.post("/send")
async def send_email(to: str, subject: str, body: str):
    """Send an email"""
    service = get_gmail_service()
    if not service:
        raise HTTPException(status_code=401, detail="Not authenticated")
    
    try:
        message = MIMEText(body)
        message['to'] = to
        message['subject'] = subject
        
        raw_message = base64.urlsafe_b64encode(message.as_bytes()).decode('utf-8')
        
        sent_message = service.users().messages().send(
            userId='me',
            body={'raw': raw_message}
        ).execute()
        
        return {"message": "Email sent successfully", "id": sent_message['id']}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to send email: {str(e)}")

@router.post("/labels/{message_id}")
async def modify_labels(message_id: str, add_labels: List[str] = [], remove_labels: List[str] = []):
    """Add or remove labels from an email"""
    service = get_gmail_service()
    if not service:
        raise HTTPException(status_code=401, detail="Not authenticated")
    
    try:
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
        
        return {"message": "Labels updated successfully"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to modify labels: {str(e)}")

# Category-specific endpoints
@router.get("/starred")
async def fetch_starred(max_results: int = Query(default=20, le=100)):
    """Fetch starred emails"""
    return await fetch_emails(max_results=max_results, query="is:starred")

@router.get("/sent")
async def fetch_sent(max_results: int = Query(default=20, le=100)):
    """Fetch sent emails"""
    return await fetch_emails(max_results=max_results, query="in:sent")

@router.get("/drafts")
async def fetch_drafts(max_results: int = Query(default=20, le=100)):
    """Fetch draft emails"""
    service = get_gmail_service()
    if not service:
        raise HTTPException(status_code=401, detail="Not authenticated")
    
    try:
        results = service.users().drafts().list(userId='me', maxResults=max_results).execute()
        drafts = results.get('drafts', [])
        
        # Format drafts to match email structure
        emails = []
        for draft in drafts:
            draft_detail = service.users().drafts().get(userId='me', id=draft['id']).execute()
            message = draft_detail['message']
            headers = message['payload']['headers']
            
            emails.append({
                'id': message['id'],
                'thread_id': message.get('threadId', ''),
                'snippet': message.get('snippet', ''),
                'from': next((h['value'] for h in headers if h['name'] == 'From'), ''),
                'to': next((h['value'] for h in headers if h['name'] == 'To'), ''),
                'subject': next((h['value'] for h in headers if h['name'] == 'Subject'), '(No Subject)'),
                'date': next((h['value'] for h in headers if h['name'] == 'Date'), ''),
                'labels': ['DRAFT'],
            })
        
        return {'emails': emails, 'next_page_token': results.get('nextPageToken')}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to fetch drafts: {str(e)}")

@router.get("/archive")
async def fetch_archive(max_results: int = Query(default=20, le=100)):
    """Fetch archived emails (not in inbox)"""
    return await fetch_emails(max_results=max_results, query="-in:inbox -in:trash -in:spam")

@router.get("/trash")
async def fetch_trash(max_results: int = Query(default=20, le=100)):
    """Fetch emails in trash"""
    return await fetch_emails(max_results=max_results, query="in:trash")

# Tag management endpoints
@router.get("/tags")
async def get_tags():
    """Get all user-created Gmail labels (tags)"""
    service = get_gmail_service()
    if not service:
        raise HTTPException(status_code=401, detail="Not authenticated")
    
    try:
        results = service.users().labels().list(userId='me').execute()
        labels = results.get('labels', [])
        
        # Filter for user-created labels only (not system labels)
        user_labels = [
            {
                'id': label['id'],
                'name': label['name'],
                'type': label.get('type', 'user'),
                'color': label.get('color', {}),
                'messagesTotal': label.get('messagesTotal', 0),
                'messagesUnread': label.get('messagesUnread', 0)
            }
            for label in labels
            if label['type'] == 'user'
        ]
        
        return {'tags': user_labels}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to fetch tags: {str(e)}")

@router.post("/tags")
async def create_tag(name: str, color_background: Optional[str] = None, color_text: Optional[str] = None):
    """Create a new Gmail label (tag)"""
    service = get_gmail_service()
    if not service:
        raise HTTPException(status_code=401, detail="Not authenticated")
    
    try:
        label_object = {
            'name': name,
            'labelListVisibility': 'labelShow',
            'messageListVisibility': 'show'
        }
        
        # Add color if provided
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
        
        return {
            'message': 'Tag created successfully',
            'tag': {
                'id': created_label['id'],
                'name': created_label['name'],
                'color': created_label.get('color', {})
            }
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to create tag: {str(e)}")

@router.delete("/tags/{label_id}")
async def delete_tag(label_id: str):
    """Delete a Gmail label (tag)"""
    service = get_gmail_service()
    if not service:
        raise HTTPException(status_code=401, detail="Not authenticated")
    
    try:
        service.users().labels().delete(userId='me', id=label_id).execute()
        return {'message': 'Tag deleted successfully'}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to delete tag: {str(e)}")

@router.get("/tags/{label_id}/emails")
async def get_emails_by_tag(label_id: str, max_results: int = Query(default=20, le=100)):
    """Get all emails with a specific tag"""
    service = get_gmail_service()
    if not service:
        raise HTTPException(status_code=401, detail="Not authenticated")
    
    try:
        return await fetch_emails(max_results=max_results, query=f"label:{label_id}")
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to fetch tagged emails: {str(e)}")

@router.post("/tags/{label_id}/assign/{message_id}")
async def assign_tag_to_email(label_id: str, message_id: str):
    """Assign a tag to an email"""
    return await modify_labels(message_id=message_id, add_labels=[label_id])

@router.delete("/tags/{label_id}/remove/{message_id}")
async def remove_tag_from_email(label_id: str, message_id: str):
    """Remove a tag from an email"""
    return await modify_labels(message_id=message_id, remove_labels=[label_id])