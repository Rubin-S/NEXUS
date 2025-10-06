"""
Gmail API endpoints - Authentication and Gmail operations.
Thin layer that uses GmailService and EmailService.
"""

from typing import List, Optional

from fastapi import APIRouter, HTTPException, Query, Request
from fastapi.responses import RedirectResponse

from ....core import get_logger, GmailAPIException, NotFoundException
from ....models.email import EmailList, Email, EmailCreate, SuccessResponse
from ....services import get_gmail_service, get_email_service

logger = get_logger(__name__)

router = APIRouter(prefix="/gmail", tags=["gmail"])

# Service instances
gmail_service = get_gmail_service()
email_service = get_email_service()


# ============= AUTHENTICATION =============

@router.get("/auth/url")
async def get_auth_url():
    """Generate Gmail OAuth URL."""
    try:
        auth_url = gmail_service.generate_auth_url()
        return {"auth_url": auth_url}
    except Exception as e:
        logger.error(f"Failed to generate auth URL: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/auth/callback")
async def auth_callback(code: str = Query(...), state: Optional[str] = Query(None)):
    """Handle OAuth callback."""
    try:
        gmail_service.handle_oauth_callback(code, state)
        return RedirectResponse(url="http://localhost:3000/auth/success")
    except Exception as e:
        logger.error(f"OAuth callback failed: {e}")
        raise HTTPException(status_code=500, detail=f"Authentication failed: {str(e)}")


@router.get("/auth/status")
async def get_auth_status():
    """Check authentication status."""
    try:
        is_authenticated = gmail_service.is_authenticated()
        
        if is_authenticated:
            profile = gmail_service.get_user_profile()
            return {
                "authenticated": True,
                "email": profile.get("emailAddress"),
                "profile": profile
            }
        
        return {"authenticated": False}
    except Exception as e:
        logger.error(f"Failed to check auth status: {e}")
        return {"authenticated": False, "error": str(e)}


# ============= EMAILS =============

@router.get("/emails", response_model=EmailList)
async def list_emails(
    max_results: int = Query(20, ge=1, le=100),
    page_token: Optional[str] = Query(None),
    query: Optional[str] = Query(None),
    label_ids: Optional[str] = Query(None)
):
    """
    List emails with optional filters.
    
    Args:
        max_results: Maximum results to return (1-100)
        page_token: Pagination token
        query: Gmail search query
        label_ids: Comma-separated label IDs
    """
    try:
        labels = label_ids.split(',') if label_ids else None
        
        emails, next_token = email_service.list_emails(
            max_results=max_results,
            page_token=page_token,
            query=query,
            label_ids=labels
        )
        
        return EmailList(
            emails=emails,
            next_page_token=next_token,
            total=len(emails)
        )
    except GmailAPIException as e:
        logger.error(f"Failed to list emails: {e}")
        raise HTTPException(status_code=e.status_code, detail=str(e))
    except Exception as e:
        logger.error(f"Unexpected error listing emails: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/emails/{email_id}", response_model=Email)
async def get_email(email_id: str):
    """Get email by ID."""
    try:
        email = email_service.get_email_by_id(email_id)
        return email
    except NotFoundException as e:
        raise HTTPException(status_code=404, detail=str(e))
    except GmailAPIException as e:
        raise HTTPException(status_code=e.status_code, detail=str(e))
    except Exception as e:
        logger.error(f"Failed to get email {email_id}: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/emails/send", response_model=SuccessResponse)
async def send_email(email_data: EmailCreate):
    """Send an email."""
    try:
        message_id = email_service.send_email(email_data)
        return SuccessResponse(
            success=True,
            message=f"Email sent successfully: {message_id}",
            data={"id": message_id}
        )
    except GmailAPIException as e:
        raise HTTPException(status_code=e.status_code, detail=str(e))
    except Exception as e:
        logger.error(f"Failed to send email: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/starred", response_model=EmailList)
async def get_starred_emails(max_results: int = Query(20, ge=1, le=100)):
    """Get starred emails."""
    try:
        emails, next_token = email_service.list_emails(
            max_results=max_results,
            label_ids=['STARRED']
        )
        return EmailList(emails=emails, next_page_token=next_token)
    except Exception as e:
        logger.error(f"Failed to get starred emails: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/sent", response_model=EmailList)
async def get_sent_emails(max_results: int = Query(20, ge=1, le=100)):
    """Get sent emails."""
    try:
        emails, next_token = email_service.list_emails(
            max_results=max_results,
            label_ids=['SENT']
        )
        return EmailList(emails=emails, next_page_token=next_token)
    except Exception as e:
        logger.error(f"Failed to get sent emails: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/drafts")
async def get_drafts():
    """Get draft emails."""
    try:
        drafts = gmail_service.list_drafts()
        return {"drafts": drafts}
    except Exception as e:
        logger.error(f"Failed to get drafts: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/trash", response_model=EmailList)
async def get_trash_emails(max_results: int = Query(20, ge=1, le=100)):
    """Get emails in trash."""
    try:
        emails, next_token = email_service.list_emails(
            max_results=max_results,
            label_ids=['TRASH']
        )
        return EmailList(emails=emails, next_page_token=next_token, total=len(emails))
    except Exception as e:
        logger.error(f"Failed to get trash emails: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/archive", response_model=EmailList)
async def get_archived_emails(max_results: int = Query(20, ge=1, le=100)):
    """Get archived emails (not in inbox, not in trash)."""
    try:
        # Archived means it's removed from inbox but not in trash/spam
        emails, next_token = email_service.list_emails(
            max_results=max_results,
            query="-in:inbox -in:trash -in:spam"
        )
        return EmailList(emails=emails, next_page_token=next_token, total=len(emails))
    except Exception as e:
        logger.error(f"Failed to get archived emails: {e}")
        raise HTTPException(status_code=500, detail=str(e))


# ============= EMAIL ACTIONS =============

@router.post("/emails/{email_id}/read", response_model=SuccessResponse)
async def mark_as_read(email_id: str):
    """Mark email as read."""
    try:
        email_service.mark_as_read(email_id)
        return SuccessResponse(success=True, message="Email marked as read")
    except Exception as e:
        logger.error(f"Failed to mark as read: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/emails/{email_id}/unread", response_model=SuccessResponse)
async def mark_as_unread(email_id: str):
    """Mark email as unread."""
    try:
        email_service.mark_as_unread(email_id)
        return SuccessResponse(success=True, message="Email marked as unread")
    except Exception as e:
        logger.error(f"Failed to mark as unread: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/emails/{email_id}/star", response_model=SuccessResponse)
async def star_email(email_id: str):
    """Star an email."""
    try:
        email_service.star_email(email_id)
        return SuccessResponse(success=True, message="Email starred")
    except Exception as e:
        logger.error(f"Failed to star email: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/emails/{email_id}/unstar", response_model=SuccessResponse)
async def unstar_email(email_id: str):
    """Unstar an email."""
    try:
        email_service.unstar_email(email_id)
        return SuccessResponse(success=True, message="Email unstarred")
    except Exception as e:
        logger.error(f"Failed to unstar email: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/emails/{email_id}/archive", response_model=SuccessResponse)
async def archive_email(email_id: str):
    """Archive an email."""
    try:
        email_service.archive_email(email_id)
        return SuccessResponse(success=True, message="Email archived")
    except Exception as e:
        logger.error(f"Failed to archive email: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/emails/{email_id}/trash", response_model=SuccessResponse)
async def trash_email(email_id: str):
    """Move email to trash."""
    try:
        email_service.trash_email(email_id)
        return SuccessResponse(success=True, message="Email moved to trash")
    except Exception as e:
        logger.error(f"Failed to trash email: {e}")
        raise HTTPException(status_code=500, detail=str(e))


# ============= LABELS =============

@router.get("/labels")
async def get_labels():
    """Get all Gmail labels."""
    try:
        labels = gmail_service.list_labels()
        return {"labels": labels}
    except Exception as e:
        logger.error(f"Failed to get labels: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/labels")
async def create_label(name: str):
    """Create a new label."""
    try:
        label = gmail_service.create_label(name)
        return {"label": label}
    except Exception as e:
        logger.error(f"Failed to create label: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.delete("/labels/{label_id}", response_model=SuccessResponse)
async def delete_label(label_id: str):
    """Delete a label."""
    try:
        gmail_service.delete_label(label_id)
        return SuccessResponse(success=True, message="Label deleted")
    except Exception as e:
        logger.error(f"Failed to delete label: {e}")
        raise HTTPException(status_code=500, detail=str(e))


# ============= TAGS (Alias for Labels) =============

@router.get("/tags")
async def get_tags():
    """Get all Gmail labels (tags). Alias for /labels."""
    return await get_labels()


@router.post("/tags")
async def create_tag(name: str):
    """Create a new label (tag). Alias for /labels."""
    return await create_label(name)


@router.delete("/tags/{tag_id}", response_model=SuccessResponse)
async def delete_tag(tag_id: str):
    """Delete a label (tag). Alias for /labels."""
    return await delete_label(tag_id)


@router.get("/tags/{tag_id}/emails", response_model=EmailList)
async def get_emails_by_tag(
    tag_id: str,
    max_results: int = Query(20, ge=1, le=100)
):
    """Get all emails with a specific tag."""
    try:
        emails, next_token = email_service.list_emails(
            max_results=max_results,
            label_ids=[tag_id]
        )
        return EmailList(emails=emails, next_page_token=next_token, total=len(emails))
    except Exception as e:
        logger.error(f"Failed to get emails by tag: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/tags/{tag_id}/assign/{message_id}", response_model=SuccessResponse)
async def assign_tag_to_email(tag_id: str, message_id: str):
    """Assign a tag to an email."""
    try:
        email_service.add_label(message_id, tag_id)
        return SuccessResponse(success=True, message="Tag assigned to email")
    except Exception as e:
        logger.error(f"Failed to assign tag: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.delete("/tags/{tag_id}/remove/{message_id}", response_model=SuccessResponse)
async def remove_tag_from_email(tag_id: str, message_id: str):
    """Remove a tag from an email."""
    try:
        email_service.remove_label(message_id, tag_id)
        return SuccessResponse(success=True, message="Tag removed from email")
    except Exception as e:
        logger.error(f"Failed to remove tag: {e}")
        raise HTTPException(status_code=500, detail=str(e))
