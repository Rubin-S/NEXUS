"""
AI-related Pydantic models for request/response validation.
"""

from typing import List, Optional, Literal
from pydantic import BaseModel, Field, ConfigDict


class EmailForAI(BaseModel):
    """Email data for AI processing."""
    id: str = Field(..., description="Email ID")
    subject: str = Field(..., description="Email subject")
    body: str = Field(..., description="Email body")
    from_: Optional[str] = Field(None, alias="from", description="Sender")
    
    model_config = ConfigDict(populate_by_name=True)


class SmartReplyRequest(BaseModel):
    """Request model for smart reply generation."""
    id: str = Field(..., description="Email ID")
    subject: str = Field(..., description="Email subject")
    body: str = Field(..., description="Email body")
    from_: Optional[str] = Field(None, alias="from", description="Sender")
    num_replies: int = Field(default=3, ge=1, le=5, description="Number of replies")
    tone: Literal["professional", "friendly", "brief", "formal"] = Field(
        default="professional",
        description="Reply tone"
    )
    
    model_config = ConfigDict(populate_by_name=True)


class SmartReplyResponse(BaseModel):
    """Response model for smart replies."""
    email_id: str = Field(..., description="Email ID")
    replies: List[str] = Field(..., description="Generated reply suggestions")


class SummarizeRequest(BaseModel):
    """Request model for email summarization."""
    id: str = Field(..., description="Email ID")
    subject: str = Field(..., description="Email subject")
    body: str = Field(..., description="Email body")
    from_: Optional[str] = Field(None, alias="from", description="Sender")
    max_length: int = Field(default=100, ge=50, le=500, description="Max summary length")
    
    model_config = ConfigDict(populate_by_name=True)


class SummarizeResponse(BaseModel):
    """Response model for summarization."""
    email_id: str = Field(..., description="Email ID")
    summary: str = Field(..., description="Email summary")
    key_points: List[str] = Field(default_factory=list, description="Key points")
    sentiment: str = Field(..., description="Detected sentiment")
    urgency: str = Field(..., description="Urgency level")
    action_required: bool = Field(default=False, description="Action required")
    category: str = Field(..., description="Email category")
    intent: str = Field(default="inform", description="Email intent")


class GenerateReplyRequest(BaseModel):
    """Request model for full reply generation."""
    id: str = Field(..., description="Email ID")
    subject: str = Field(..., description="Email subject")
    body: str = Field(..., description="Email body")
    from_: Optional[str] = Field(None, alias="from", description="Sender")
    tone: Literal["professional", "friendly", "brief", "formal"] = Field(
        default="professional",
        description="Reply tone"
    )
    context: Optional[str] = Field(None, description="Additional context for reply")
    
    model_config = ConfigDict(populate_by_name=True)


class GenerateReplyResponse(BaseModel):
    """Response model for generated reply."""
    email_id: str = Field(..., description="Email ID")
    reply: str = Field(..., description="Generated reply text")
    tone: str = Field(..., description="Tone used")


class ActionItemsRequest(BaseModel):
    """Request model for action item extraction."""
    id: str = Field(..., description="Email ID")
    subject: str = Field(..., description="Email subject")
    body: str = Field(..., description="Email body")
    from_: Optional[str] = Field(None, alias="from", description="Sender")
    
    model_config = ConfigDict(populate_by_name=True)


class ActionItemsResponse(BaseModel):
    """Response model for action items."""
    email_id: str = Field(..., description="Email ID")
    action_items: List[str] = Field(..., description="Extracted action items")


class SimpleEmailForBatch(BaseModel):
    """Simplified email for batch processing."""
    id: str
    subject: str
    body: str
    from_: Optional[str] = Field(None, alias="from")
    model_config = ConfigDict(populate_by_name=True)

class BatchAnalyzeRequest(BaseModel):
    """Request model for batch email analysis."""
    emails: List[SimpleEmailForBatch] = Field(..., max_items=50, description="Emails to analyze")


class EmailCategoryResult(BaseModel):
    """Single email categorization result."""
    email_id: str = Field(..., description="Email ID")
    category: str = Field(..., description="Assigned category")
    confidence: float = Field(..., ge=0.0, le=1.0, description="Confidence score")
    urgency: str = Field(..., description="Urgency level")


class BatchAnalyzeResponse(BaseModel):
    """Response model for batch analysis."""
    categories: dict = Field(..., description="Categories with email IDs")
