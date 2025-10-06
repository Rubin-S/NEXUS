"""
Email-related Pydantic models for request/response validation.
"""

from typing import Optional, List
from pydantic import BaseModel, Field, ConfigDict
from datetime import datetime


class EmailAddress(BaseModel):
    """Email address model."""
    email: str = Field(..., description="Email address")
    name: Optional[str] = Field(None, description="Display name")


class EmailBase(BaseModel):
    """Base email model with common fields."""
    id: str = Field(..., description="Unique email identifier")
    thread_id: Optional[str] = Field(None, description="Thread identifier")
    subject: Optional[str] = Field(None, description="Email subject")
    snippet: Optional[str] = Field(None, description="Email snippet/preview")
    
    from_: Optional[str] = Field(None, alias="from", description="Sender email")
    to: Optional[str] = Field(None, description="Recipient email")
    date: Optional[str] = Field(None, description="Email date")
    
    labels: List[str] = Field(default_factory=list, description="Gmail labels")
    
    model_config = ConfigDict(populate_by_name=True)  # Allow both 'from' and 'from_'


class Email(EmailBase):
    """Full email model with body content."""
    body: Optional[str] = Field(None, description="Email body (HTML or plain text)")
    is_read: bool = Field(default=False, description="Read status")
    is_starred: bool = Field(default=False, description="Starred status")
    has_attachments: bool = Field(default=False, description="Has attachments flag")
    
    # Custom tags (user-defined)
    tags: List[str] = Field(default_factory=list, description="Custom user tags")


class EmailList(BaseModel):
    """Email list response model."""
    emails: List[Email] = Field(..., description="List of emails")  # Changed from EmailBase to Email to include body
    next_page_token: Optional[str] = Field(None, description="Pagination token")
    total: Optional[int] = Field(None, description="Total number of emails")


class EmailCreate(BaseModel):
    """Model for creating/sending email."""
    to: str = Field(..., description="Recipient email address")
    subject: str = Field(..., description="Email subject")
    body: str = Field(..., description="Email body (HTML or plain text)")
    cc: Optional[List[str]] = Field(None, description="CC recipients")
    bcc: Optional[List[str]] = Field(None, description="BCC recipients")


class EmailUpdate(BaseModel):
    """Model for updating email metadata."""
    is_read: Optional[bool] = Field(None, description="Mark as read/unread")
    is_starred: Optional[bool] = Field(None, description="Star/unstar")
    labels: Optional[List[str]] = Field(None, description="Update labels")
    tags: Optional[List[str]] = Field(None, description="Update custom tags")


class EmailSearch(BaseModel):
    """Model for email search queries."""
    query: str = Field(..., description="Search query string")
    category: Optional[str] = Field(None, description="Filter by category")
    tags: Optional[List[str]] = Field(None, description="Filter by tags")
    is_read: Optional[bool] = Field(None, description="Filter by read status")
    has_attachments: Optional[bool] = Field(None, description="Filter by attachments")
    from_date: Optional[datetime] = Field(None, description="Date range start")
    to_date: Optional[datetime] = Field(None, description="Date range end")
    max_results: int = Field(default=50, le=100, description="Maximum results")
    page_token: Optional[str] = Field(None, description="Pagination token")


class EmailAnalysis(BaseModel):
    """Email AI analysis result."""
    sentiment: str = Field(..., description="Email sentiment (positive/neutral/negative)")
    urgency: str = Field(..., description="Urgency level (high/medium/low)")
    category: str = Field(..., description="Email category")
    summary: str = Field(..., description="Brief summary")
    key_points: List[str] = Field(default_factory=list, description="Key points extracted")
    action_required: bool = Field(default=False, description="Action required flag")


# Response models
class SuccessResponse(BaseModel):
    """Generic success response."""
    success: bool = Field(default=True)
    message: str = Field(..., description="Success message")
    data: Optional[dict] = Field(None, description="Additional data")


class ErrorResponse(BaseModel):
    """Generic error response."""
    success: bool = Field(default=False)
    message: str = Field(..., description="Error message")
    details: Optional[dict] = Field(None, description="Error details")
